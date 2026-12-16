"""Orchestrate retrieval, provider use and verified explanation publication."""

from contextlib import AbstractContextManager
from dataclasses import dataclass
from time import monotonic
from typing import Protocol

from app.application.explanation_profile import ExplanationProfile
from app.application.llm_port import ProviderError
from app.application.rag_context import ExplanationGate, RagReader, prepare_request, retrieve_passages, validated_explanation


@dataclass(frozen=True, slots=True)
class ExplanationSnapshot:
    knowledge_version: str
    section_ids: tuple[str, ...]
    technical_counts: dict[str, int]
    policy_counts: dict[str, int]
    duties: tuple[tuple[str, str, str], ...]


@dataclass(frozen=True, slots=True)
class AttemptOutcome:
    status: str
    reason: str | None
    payload: dict | None
    citations: tuple[tuple[int, str], ...]
    actual: int | None
    input_tokens: int | None
    output_tokens: int | None
    latency: int
    model_revision: str | None


class ExplanationStore(Protocol):
    def snapshot(self, analysis_id: str) -> AbstractContextManager[tuple[ExplanationSnapshot, RagReader]]: ...
    def blocked(self, analysis_id: str, reason: str) -> dict: ...
    def reserve(self, analysis_id: str, profile: ExplanationProfile, amount: int) -> tuple[str | None, dict | None]: ...
    def finish(self, analysis_id: str, attempt_id: str, result: AttemptOutcome) -> dict: ...


def request_explanation(store: ExplanationStore, analysis_id: str, profile: ExplanationProfile | ProviderError) -> dict:
    if isinstance(profile, ProviderError):
        return store.blocked(analysis_id, profile.code)
    try:
        with store.snapshot(analysis_id) as (snapshot, reader):
            passages = retrieve_passages(reader, snapshot.knowledge_version, snapshot.section_ids)
            context, input_upper = prepare_request(
                passages, snapshot.duties, snapshot.technical_counts, context_limit=profile.context_limit,
                output_tokens=profile.output_tokens,
            )
    except ExplanationGate as error:
        return store.blocked(analysis_id, str(error))
    attempt_id, blocked = store.reserve(analysis_id, profile, profile.reservation(input_upper))
    if attempt_id is None:
        assert blocked is not None
        return blocked

    start = monotonic()
    answer = None
    payload = None
    citations = ()
    try:
        answer = profile.provider.explain(context)
        # A provider call runs outside SQLite transactions. Recheck the pinned evidence before publishing.
        with store.snapshot(analysis_id) as (current, reader):
            try:
                refreshed = retrieve_passages(reader, current.knowledge_version, current.section_ids)
            except ExplanationGate as error:
                raise ExplanationGate("SOURCE_INTEGRITY_FAILURE") from error
            if current != snapshot or refreshed != passages:
                raise ExplanationGate("SOURCE_INTEGRITY_FAILURE")
        payload, citations = validated_explanation(
            answer.candidate, passages, snapshot.duties, snapshot.technical_counts, snapshot.policy_counts,
        )
        status, reason, actual = "SUCCEEDED", None, answer.actual_cost_micros
    except ProviderError as error:
        status = "REJECTED" if error.rejected else "UNAVAILABLE"
        reason, actual = error.code, 0 if error.not_sent else None
    except ExplanationGate as error:
        status, reason, actual = "REJECTED", str(error), answer.actual_cost_micros if answer else None
    return store.finish(analysis_id, attempt_id, AttemptOutcome(
        status, reason, payload, citations, actual, answer.input_tokens if answer else None,
        answer.output_tokens if answer else None, int((monotonic() - start) * 1000),
        answer.model_revision if answer else None,
    ))
