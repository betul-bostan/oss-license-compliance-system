"""SQLite implementation of the explanation persistence and snapshot port."""

from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import asdict
import json

from app.application.create_explanation import AttemptOutcome, ExplanationSnapshot
from app.application.explanation_profile import ExplanationProfile
from app.application.rag_context import RagReader
from app.infrastructure import explanation_attempts
from app.infrastructure.analysis_database import AnalysisDatabase
from app.infrastructure.analysis_read import core_row
from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader


class SqliteExplanationStore:
    def __init__(self, database: AnalysisDatabase) -> None:
        self.database = database

    @contextmanager
    def snapshot(self, analysis_id: str) -> Iterator[tuple[ExplanationSnapshot, RagReader]]:
        with self.database.connect() as connection:
            connection.execute("BEGIN")
            analysis = core_row(connection, analysis_id)
            rows = connection.execute(
                """SELECT c.status,c.source_section_ids,c.obligations,p.status AS policy
                   FROM compatibility_results c JOIN policy_decisions p ON p.compatibility_result_id=c.id
                   JOIN dependencies
                   ON dependencies.id=dependency_id WHERE analysis_id=? ORDER BY node_key""", (analysis_id,),
            ).fetchall()
            ids = tuple(section_id for row in rows if row["status"] != "UNKNOWN"
                        for section_id in json.loads(row["source_section_ids"]))
            counts = dict(Counter(row["status"] for row in rows))
            policies = dict(Counter(row["policy"] for row in rows))
            duties = tuple(
                (item["sectionId"], item["action"], item["fulfillmentStatus"])
                for row in rows if row["status"] != "UNKNOWN" for item in json.loads(row["obligations"])
            )
            yield ExplanationSnapshot(analysis["knowledge_version"], tuple(dict.fromkeys(ids)),
                                      counts, policies, tuple(dict.fromkeys(duties))), SqliteKnowledgeReader(connection)

    def blocked(self, analysis_id: str, reason: str) -> dict:
        with self.database.connect() as connection:
            core_row(connection, analysis_id)
            return explanation_attempts.record_blocked(connection, analysis_id, reason)

    def reserve(self, analysis_id: str, profile: ExplanationProfile, amount: int) -> tuple[str | None, dict | None]:
        with self.database.connect() as connection:
            return explanation_attempts.reserve(connection, analysis_id, profile, amount)

    def finish(self, analysis_id: str, attempt_id: str, result: AttemptOutcome) -> dict:
        with self.database.connect() as connection:
            return explanation_attempts.finish(connection, analysis_id, attempt_id, **asdict(result))
