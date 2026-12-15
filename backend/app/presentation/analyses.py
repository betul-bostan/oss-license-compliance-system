"""The DES-005 analysis, history, dependency, policy and report routes."""

from base64 import urlsafe_b64decode, urlsafe_b64encode
from binascii import Error as EncodingError
from contextlib import nullcontext
from datetime import datetime
import json
from time import monotonic
from typing import Annotated, Literal
from uuid import UUID

from fastapi import APIRouter, Query, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator
from python_multipart.exceptions import MultipartParseError
from starlette.datastructures import UploadFile
from starlette.exceptions import HTTPException
from starlette.formparsers import MultiPartException

from app.application.analyze_npm import NoUsableInput, analyze_npm
from app.application.assess_licenses import assess_analysis
from app.domain.compatibility import CompatibilityEngine
from app.domain.input_limits import InputLimits
from app.domain.institution_policy import EXAMPLE_POLICY, EXAMPLE_SCOPE
from app.domain.npm_inputs import InputError, read_json_object
from app.domain.spdx_normalization import normalize_license
from app.domain.technical_rules import RAG_RULES
from app.infrastructure import analysis_read
from app.infrastructure.analysis_database import PROJECT_ID
from app.infrastructure.analysis_snapshot import save_analysis
from app.infrastructure.npm_registry import NpmRegistryClient
from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader
from app.settings import input_limits_from_env

router = APIRouter(prefix="/api/v1/analyses", tags=["analyses"])
OPTIONS_LIMIT = 64 * 1024
PageSize = Annotated[int, Query(ge=1, le=100)]
Cursor = Annotated[str | None, Query(max_length=512)]


class ApiError(ValueError):
    def __init__(self, status: int, code: str, message: str, *, files: list | None = None, fields: list | None = None):
        self.status = status
        self.payload = {"error": {"code": code, "message": message, "fields": fields or [], "files": files or []}}


class UsageContext(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    targetLicenseExpression: Annotated[str, Field(max_length=4096)] | None = None
    integration: Literal["COMBINED", "INDEPENDENT"] | None = None
    distribution: list[Literal["INTERNAL", "DISTRIBUTED", "NETWORK_ACCESS"]] | None = None
    modified: bool | None = None

    @model_validator(mode="after")
    def check_scope(self):
        if self.distribution is not None and (
            not self.distribution or len(self.distribution) != len(set(self.distribution))
            or ("INTERNAL" in self.distribution and len(self.distribution) != 1)
        ):
            raise ValueError("Invalid distribution scope")
        if self.targetLicenseExpression is not None:
            candidate = normalize_license(self.targetLicenseExpression)
            if candidate.expression_tree is None:
                raise ValueError("Target must be a structural SPDX expression")
        return self


class AnalysisOptions(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    registryEnrichment: bool = False
    usageContext: UsageContext = Field(default_factory=UsageContext)


def _request_cursor(cursor: str | None, scope: str, *, history: bool = False) -> tuple[str, str]:
    if cursor is None:
        return "", ""
    try:
        decoded = json.loads(urlsafe_b64decode(cursor))
        decoded_scope, time, identifier = decoded
        if not isinstance(decoded, list) or decoded_scope != scope or str(UUID(identifier)) != identifier:
            raise ValueError
        if history:
            if not isinstance(time, str) or not time.endswith("Z") or datetime.fromisoformat(time).tzinfo is None:
                raise ValueError
        elif time != "":
            raise ValueError
        if _make_cursor(scope, time, identifier) != cursor:
            raise ValueError
    except (ValueError, TypeError, AttributeError, EncodingError) as error:
        raise ApiError(422, "INVALID_CURSOR", "Sayfalama imleci geçersiz.") from error
    return time, identifier


def _make_cursor(scope: str, time: str, key: str) -> str:
    return urlsafe_b64encode(json.dumps([scope, time, key], separators=(",", ":")).encode()).decode()


async def _upload(request: Request, limits: InputLimits) -> tuple[dict[str, bytes], AnalysisOptions]:
    if request.headers.get("content-type", "").split(";", 1)[0].strip().lower() != "multipart/form-data":
        raise ApiError(415, "UNSUPPORTED_MEDIA_TYPE", "multipart/form-data yüklemesi gerekli.")
    size = 0

    async def bounded_receive() -> dict:
        nonlocal size
        msg = await request.receive()
        size += len(msg.get("body", b""))
        if size > 2 * limits.max_bytes + OPTIONS_LIMIT + 16 * 1024:
            raise MultiPartException("ANALYSIS_BODY_LIMIT")
        return msg

    bounded = Request(request.scope, receive=bounded_receive)
    files = {}
    options = AnalysisOptions()
    try:
        async with bounded.form(max_files=2, max_fields=1, max_part_size=OPTIONS_LIMIT) as form:
            seen = set()
            for field, item in form.multi_items():
                if field in seen:
                    raise ApiError(422, "DUPLICATE_PART", "Yükleme alanı yinelendi.")
                seen.add(field)
                if field in {"manifest", "lockfile"} and isinstance(item, UploadFile):
                    data = await item.read(limits.max_bytes + 1)
                    if len(data) > limits.max_bytes:
                        raise ApiError(413, "FILE_TOO_LARGE", "Dosya boyutu sınırı aşıldı.")
                    files[field] = data
                elif field == "options" and isinstance(item, str):
                    try:
                        options = AnalysisOptions.model_validate(
                            read_json_object(item.encode(), InputLimits(max_bytes=OPTIONS_LIMIT))
                        )
                    except (InputError, ValidationError) as error:
                        raise ApiError(422, "INVALID_OPTIONS", "Analiz seçenekleri geçersiz.") from error
                else:
                    raise ApiError(422, "INVALID_PART", "Yükleme alanı geçersiz.")
    except (MultipartParseError, MultiPartException, HTTPException) as error:
        if size > 2 * limits.max_bytes + OPTIONS_LIMIT + 16 * 1024:
            raise ApiError(413, "REQUEST_TOO_LARGE", "Yükleme boyutu sınırı aşıldı.") from error
        raise ApiError(400, "INVALID_MULTIPART", "Yükleme biçimi okunamadı.") from error
    return files, options


def _create(request: Request, files: dict[str, bytes], options: AnalysisOptions, limits: InputLimits) -> JSONResponse:
    start = monotonic()
    registry = NpmRegistryClient() if options.registryEnrichment and "lockfile" in files else nullcontext()
    try:
        with registry as reader:
            analyzed = analyze_npm(files.get("manifest"), files.get("lockfile"), limits=limits, registry=reader)
    except NoUsableInput as error:
        raise ApiError(422, "NO_USABLE_INPUT", "Analiz için geçerli bir npm dosyası gerekli.", files=[
            {"file": row.file, "status": row.status, "reasonCode": row.reason_code} for row in error.file_statuses
        ]) from error
    usage = options.usageContext.model_dump()
    context = {
        "integration": options.usageContext.integration, "modified": options.usageContext.modified,
        "distribution": tuple(options.usageContext.distribution) if options.usageContext.distribution else None,
    }
    facts = {key: value for key, value in context.items() if value is not None}
    with request.app.state.database.connect() as connection:
        rules = getattr(request.app.state, "rules", RAG_RULES)
        decisions = assess_analysis(
            analyzed, options.usageContext.targetLicenseExpression, facts,
            CompatibilityEngine(SqliteKnowledgeReader(connection), rules), EXAMPLE_POLICY, policy_scope=EXAMPLE_SCOPE,
        )
        key = save_analysis(
            connection, analyzed, decisions, usage, knowledge_version=rules.knowledge_version,
            rule_version=rules.rule_set_version, policy_version=EXAMPLE_POLICY.policy_version,
            duration_ms=int((monotonic() - start) * 1000),
        )
        result = analysis_read.summary(connection, analysis_read.core_row(connection, key))
    return JSONResponse(result, status_code=201, headers={"Location": f"/api/v1/analyses/{key}"})


@router.post("", status_code=201, openapi_extra={"requestBody": {"required": True, "content": {"multipart/form-data": {
    "schema": {"type": "object", "properties": {
        "manifest": {"type": "string", "format": "binary"}, "lockfile": {"type": "string", "format": "binary"},
        "options": {"type": "string", "description": "JSON encoded analysis options"},
    }},
}}}})
async def create_analysis(request: Request) -> JSONResponse:
    limits = input_limits_from_env()
    files, options = await _upload(request, limits)
    return await run_in_threadpool(_create, request, files, options, limits)


@router.get("")
def history(request: Request, cursor: Cursor = None, limit: PageSize = 20) -> dict:
    when, key = _request_cursor(cursor, "history", history=True)
    with request.app.state.database.connect() as connection:
        rows = connection.execute(
            """SELECT * FROM analyses WHERE project_id=? AND (? = '' OR (created_at,id) < (?,?))
               ORDER BY created_at DESC,id DESC LIMIT ?""", (PROJECT_ID, key, when, key, limit + 1),
        ).fetchall()
    items = [analysis_read.history_item(row) for row in rows[:limit]]
    next_cursor = _make_cursor("history", rows[limit-1]["created_at"], rows[limit-1]["id"]) if len(rows) > limit else None
    return {"items": items, "nextCursor": next_cursor}


@router.get("/{analysisId}")
def get_analysis(request: Request, analysisId: UUID) -> dict:
    with request.app.state.database.connect() as connection:
        return analysis_read.summary(connection, analysis_read.core_row(connection, str(analysisId)))


@router.get("/{analysisId}/dependencies")
def get_dependencies(request: Request, analysisId: UUID, cursor: Cursor = None, limit: PageSize = 20) -> dict:
    scope = f"dependencies:{analysisId}"
    _, after = _request_cursor(cursor, scope)
    with request.app.state.database.connect() as connection:
        rows = analysis_read.dependencies(connection, analysis_read.core_row(connection, str(analysisId)), after, limit + 1)
    return {"items": rows[:limit], "nextCursor": _make_cursor(scope, "", rows[limit-1]["dependencyId"]) if len(rows) > limit else None}


@router.get("/{analysisId}/policy")
def get_policy(request: Request, analysisId: UUID, cursor: Cursor = None, limit: PageSize = 20) -> dict:
    scope = f"policy:{analysisId}"
    _, after = _request_cursor(cursor, scope)
    with request.app.state.database.connect() as connection:
        analysis_read.core_row(connection, str(analysisId))
        rows = analysis_read.policies(connection, str(analysisId), after, limit + 1)
    return {"items": rows[:limit], "nextCursor": _make_cursor(scope, "", rows[limit-1]["dependencyId"]) if len(rows) > limit else None}


@router.get("/{analysisId}/report")
def get_report(request: Request, analysisId: UUID) -> dict:
    with request.app.state.database.connect() as connection:
        return analysis_read.report(connection, analysis_read.core_row(connection, str(analysisId)))
