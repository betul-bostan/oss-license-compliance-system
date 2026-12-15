from uuid import UUID

from fastapi import APIRouter, Request
from fastapi.concurrency import run_in_threadpool

from app.application.create_explanation import request_explanation
from app.application.llm_port import ProviderError
from app.infrastructure.analysis_read import core_row, latest_explanation
from app.infrastructure.explanation_attempts import AttemptPending
from app.infrastructure.provider_configuration import live_profile
from app.infrastructure.sqlite_explanations import SqliteExplanationStore
from app.presentation.analyses import ApiError

router = APIRouter(prefix="/api/v1/analyses", tags=["explanations"])


def _explain(request: Request, analysis_id: str) -> dict:
    profile = request.app.state.explanation_profile
    if profile is None:
        try:
            profile = live_profile()
        except ProviderError as error:
            profile = error
    try:
        return request_explanation(SqliteExplanationStore(request.app.state.database), analysis_id, profile)
    except AttemptPending as error:
        raise ApiError(409, "AI_ATTEMPT_PENDING", "Bu analiz için açıklama beklemede.") from error


@router.post("/{analysisId}/explanations", status_code=201)
async def explain(request: Request, analysisId: UUID) -> dict:
    async for chunk in request.stream():
        if chunk:
            raise ApiError(422, "UNEXPECTED_BODY", "Açıklama isteği gövde kabul etmez.")
    return await run_in_threadpool(_explain, request, str(analysisId))


@router.get("/{analysisId}/explanations/latest")
def latest(request: Request, analysisId: UUID) -> dict:
    with request.app.state.database.connect() as connection:
        core_row(connection, str(analysisId))
        return latest_explanation(connection, str(analysisId))
