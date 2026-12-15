"""Retrieve exact, reviewed clauses from the version pinned on the analysis."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from hashlib import sha256
import json
import re
from typing import Protocol
from uuid import UUID

from app.application.llm_port import INSTRUCTIONS, OUTPUT_SCHEMA, ExplanationRequest
from app.domain.knowledge import KnowledgeError, Section, SectionKey
from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import InputError, read_json_object
from app.domain.spdx_normalization import SENSITIVE

MAX_CANDIDATE_BYTES = 128 * 1024
TECHNICAL_STATES = ("COMPATIBLE", "CONDITIONAL", "INCOMPATIBLE", "UNKNOWN")


class RagReader(Protocol):
    def read_section(self, knowledge_version: str, key: SectionKey) -> Section: ...
    def read_section_id(self, knowledge_version: str, section_id: str) -> tuple[SectionKey, Section]: ...


class ExplanationGate(ValueError):
    pass


@dataclass(frozen=True, slots=True)
class Passage:
    key: SectionKey
    section: Section


def retrieve_passages(reader: RagReader, version: str, ids: Iterable[str]) -> tuple[Passage, ...]:
    found: dict[str, Passage] = {}
    active: set[str] = set()

    def visit(section_id: str) -> None:
        if section_id in active:
            raise ExplanationGate("REFERENCE_UNRESOLVED")
        if section_id in found:
            return
        if len(found) >= 64:
            raise ExplanationGate("CONTEXT_LIMIT")
        active.add(section_id)
        try:
            key, candidate = reader.read_section_id(version, section_id)
            section = reader.read_section(version, key)
        except KnowledgeError as error:
            raise ExplanationGate("SOURCE_INTEGRITY_FAILURE" if "INTEGRITY" in str(error) else "SOURCE_UNAVAILABLE") from error
        if (candidate != section or section.section_id != section_id
                or sha256(section.passage.encode()).hexdigest() != section.integrity_sha256):
            raise ExplanationGate("SOURCE_INTEGRITY_FAILURE")
        if not section.rag_reviewed or not section.passage.strip() or SENSITIVE.search(section.passage):
            raise ExplanationGate("INSUFFICIENT_SOURCE_PASSAGE")
        found[section_id] = Passage(key, section)
        for _kind, target in section.cross_refs:
            visit(target)
        active.remove(section_id)

    for section_id in ids:
        visit(section_id)
    if not found:
        raise ExplanationGate("SOURCE_UNAVAILABLE")
    return tuple(found.values())


def prepare_request(passages: tuple[Passage, ...], counts: Mapping[str, int], *,
                    context_limit: int, output_tokens: int) -> tuple[ExplanationRequest, int]:
    data = json.dumps({
        "technicalCounts": {status: counts.get(status, 0) for status in TECHNICAL_STATES},
        "sources": [
            {"sectionId": part.section.section_id, "spdxId": part.key.spdx_id,
             "documentVersion": part.key.document_version, "sectionKey": part.key.section_key,
             "passage": part.section.passage} for part in passages
        ],
    }, ensure_ascii=False, separators=(",", ":"))
    # UTF-8 bytes are a conservative bound for the text tokens, with room for the protocol envelope.
    upper = len(data.encode()) + len(INSTRUCTIONS.encode()) + len(json.dumps(OUTPUT_SCHEMA).encode()) + 1024
    if upper + output_tokens > context_limit:
        raise ExplanationGate("CONTEXT_LIMIT")
    return ExplanationRequest(data, output_tokens), upper


def validated_explanation(candidate: str, passages: tuple[Passage, ...]) -> tuple[dict, tuple[tuple[int, str], ...]]:
    try:
        body = read_json_object(candidate.encode(), InputLimits(max_bytes=MAX_CANDIDATE_BYTES, max_depth=8))
    except (InputError, UnicodeError) as error:
        raise ExplanationGate("INVALID_OUTPUT_SCHEMA") from error
    claims = body.get("claims")
    if set(body) != {"text", "claims"} or not isinstance(body["text"], str) or not isinstance(claims, list) or not 1 <= len(claims) <= 16:
        raise ExplanationGate("INVALID_OUTPUT_SCHEMA")
    allowed = {item.section.section_id: item for item in passages}
    validated = []
    rows = []
    for index, claim in enumerate(claims):
        if not isinstance(claim, dict) or set(claim) != {"text", "sectionIds"}:
            raise ExplanationGate("INVALID_OUTPUT_SCHEMA")
        text, ids = claim["text"], claim["sectionIds"]
        if not isinstance(text, str) or not text.strip() or not isinstance(ids, list) or not ids:
            raise ExplanationGate("INVALID_OUTPUT_SCHEMA")
        if not all(isinstance(value, str) for value in ids) or len(set(ids)) != len(ids):
            raise ExplanationGate("INVALID_OUTPUT_SCHEMA")
        citations = []
        for section_id in ids:
            try:
                if str(UUID(section_id)) != section_id:
                    raise ValueError
            except ValueError as error:
                raise ExplanationGate("INVALID_CITATION") from error
            part = allowed.get(section_id)
            if part is None:
                raise ExplanationGate("INVALID_CITATION")
            # Only complete, reviewed source extracts qualify. A cited ID alone is not support.
            if re.sub(r"\s+", " ", text.strip()) != re.sub(r"\s+", " ", part.section.passage.strip()):
                raise ExplanationGate("UNSUPPORTED_CLAIM")
            citations.append({
                "sectionId": section_id, "spdxId": part.key.spdx_id, "documentVersion": part.key.document_version,
                "sectionKey": part.key.section_key, "officialUrl": part.section.official_url,
            })
            rows.append((index, section_id))
        validated.append({"text": allowed[ids[0]].section.passage, "citations": citations})
    quoted_ids = {section_id for _, section_id in rows}
    if any(target not in quoted_ids for section_id in quoted_ids
           for _, target in allowed[section_id].section.cross_refs):
        raise ExplanationGate("UNSUPPORTED_CLAIM")
    if body["text"] != "\n".join(claim["text"] for claim in claims):
        raise ExplanationGate("DECISION_MISMATCH")
    return {"text": "Doğrulanmış lisans maddelerinden alıntılar.", "claims": validated}, tuple(rows)
