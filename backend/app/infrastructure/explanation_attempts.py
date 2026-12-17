"""Short, serialized budget and publication transactions for AI attempts."""

from datetime import UTC, datetime
import sqlite3
from uuid import uuid4

from app.application.explanation_profile import ExplanationProfile
from app.infrastructure.analysis_read import latest_explanation
from app.infrastructure.analysis_snapshot import encode, now, timestamp


class AttemptPending(RuntimeError):
    pass


def _pending(connection: sqlite3.Connection, analysis_id: str) -> None:
    if connection.execute(
        "SELECT 1 FROM ai_attempts WHERE analysis_id=? AND status='PENDING'", (analysis_id,),
    ).fetchone():
        raise AttemptPending


def _insert(connection: sqlite3.Connection, analysis_id: str, *, status: str, reason: str | None,
            at: str, profile: ExplanationProfile | None = None, reservation: int | None = None) -> str:
    attempt = str(uuid4())
    connection.execute(
        """INSERT INTO ai_attempts
           (id, analysis_id, requested_at, finished_at, status, reason_code, provider, model_id,
            schema_version, currency, tariff_ref, reserved_cost_micros)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, '0.1', ?, ?, ?)""",
        (attempt, analysis_id, at, None if status == "PENDING" else at, status, reason,
         profile.provider.provider_id if profile else None, profile.provider.model_id if profile else None,
         profile.currency if profile else None, profile.tariff_ref if profile else None, reservation),
    )
    return attempt


def record_blocked(connection: sqlite3.Connection, analysis_id: str, reason: str) -> dict:
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        _pending(connection, analysis_id)
        attempt = _insert(connection, analysis_id, status="BLOCKED", reason=reason, at=now())
        return latest_explanation(connection, analysis_id, attempt_id=attempt)


def reserve(connection: sqlite3.Connection, analysis_id: str, profile: ExplanationProfile,
            amount: int) -> tuple[str | None, dict | None]:
    instant = datetime.now(UTC)
    at = timestamp(instant)
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        _pending(connection, analysis_id)
        if not profile.period_start <= instant < profile.period_end:
            attempt = _insert(connection, analysis_id, status="BLOCKED", reason="BUDGET_PERIOD_UNVERIFIED", at=at, profile=profile)
            return None, latest_explanation(connection, analysis_id, attempt_id=attempt)
        period_start = timestamp(profile.period_start)
        if profile.request_limit is not None:
            # Count even failed or pending calls. Local blocks did not reach the provider.
            count = connection.execute(
                """SELECT COUNT(*) FROM ai_attempts WHERE provider=? AND requested_at>=?
                   AND reserved_cost_micros IS NOT NULL""",
                (profile.provider.provider_id, period_start),
            ).fetchone()[0]
            if count >= profile.request_limit or amount != 0:
                attempt = _insert(connection, analysis_id, status="BLOCKED", reason="LOCAL_REQUEST_LIMIT",
                                  at=at, profile=profile)
                return None, latest_explanation(connection, analysis_id, attempt_id=attempt)
            return _insert(connection, analysis_id, status="PENDING", reason=None, at=at,
                           profile=profile, reservation=0), None
        rows = connection.execute(
            """SELECT actual_cost_micros,reserved_cost_micros FROM ai_attempts
               WHERE currency=? AND (requested_at>=? OR (actual_cost_micros IS NULL AND reserved_cost_micros IS NOT NULL))""",
            (profile.currency, period_start),
        )
        spent = sum((row[0] if row[0] is not None else row[1]) or 0 for row in rows)
        if spent + amount > profile.budget_micros:
            attempt = _insert(connection, analysis_id, status="BLOCKED", reason="BUDGET_EXCEEDED", at=at, profile=profile)
            return None, latest_explanation(connection, analysis_id, attempt_id=attempt)
        return _insert(connection, analysis_id, status="PENDING", reason=None, at=at,
                       profile=profile, reservation=amount), None


def finish(connection: sqlite3.Connection, analysis_id: str, attempt_id: str, *, status: str,
           reason: str | None = None, payload: dict | None = None, citations: tuple[tuple[int, str], ...] = (),
           actual: int | None = None, input_tokens: int | None = None, output_tokens: int | None = None,
           latency: int | None = None, model_revision: str | None = None) -> dict:
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        updated = connection.execute(
            """UPDATE ai_attempts
               SET finished_at=?, status=?, reason_code=?, safe_payload=?, actual_cost_micros=?,
                   input_tokens=?, output_tokens=?, latency_ms=?, model_revision=?
               WHERE id=? AND analysis_id=? AND status='PENDING'""",
            (now(), status, reason, encode(payload) if payload is not None else None,
             actual, input_tokens, output_tokens, latency, model_revision, attempt_id, analysis_id),
        ).rowcount
        if not updated:
            return latest_explanation(connection, analysis_id, attempt_id=attempt_id)
        connection.executemany("INSERT INTO ai_citations VALUES (?, ?, ?)",
                               ((attempt_id, index, section_id) for index, section_id in citations))
        return latest_explanation(connection, analysis_id, attempt_id=attempt_id)


def retire_abandoned(connection: sqlite3.Connection, *, before: datetime) -> int:
    """Use only after verifying that the affected workers are no longer active."""
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        return connection.execute(
            """UPDATE ai_attempts SET status='UNAVAILABLE', finished_at=?, reason_code='ATTEMPT_INTERRUPTED'
               WHERE status='PENDING' AND requested_at<?""",
            (now(), timestamp(before)),
        ).rowcount
