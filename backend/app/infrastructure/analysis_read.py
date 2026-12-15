"""Read historical DTOs from the saved analysis, without recomputing decisions."""

from collections.abc import Iterable
import json
import sqlite3

from app.domain.knowledge import KnowledgeError
from app.infrastructure.analysis_database import PROJECT_ID
from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader


class AnalysisNotFound(LookupError):
    pass


def core_row(connection: sqlite3.Connection, analysis_id: str) -> sqlite3.Row:
    row = connection.execute(
        """SELECT analyses.*, reports.id AS report_id, reports.schema_version AS report_version
           FROM analyses JOIN reports ON reports.analysis_id = analyses.id
           WHERE analyses.id = ? AND project_id = ?""",
        (analysis_id, PROJECT_ID),
    ).fetchone()
    if row is None:
        raise AnalysisNotFound
    return row


def latest_explanation(connection: sqlite3.Connection, analysis_id: str, *, attempt_id: str | None = None) -> dict:
    if attempt_id is None:
        row = connection.execute(
            "SELECT * FROM ai_attempts WHERE analysis_id=? ORDER BY requested_at DESC, rowid DESC LIMIT 1", (analysis_id,),
        ).fetchone()
    else:
        row = connection.execute(
            "SELECT * FROM ai_attempts WHERE analysis_id=? AND id=?", (analysis_id, attempt_id),
        ).fetchone()
    return {
        "analysisId": analysis_id, "attemptId": row["id"] if row else None,
        "status": row["status"] if row else "NOT_REQUESTED",
        "reasonCode": row["reason_code"] if row else None,
        "requestedAt": row["requested_at"] if row else None,
        "finishedAt": row["finished_at"] if row else None,
        "provider": row["provider"] if row else None, "modelId": row["model_id"] if row else None,
        "modelRevision": row["model_revision"] if row else None, "schemaVersion": row["schema_version"] if row else None,
        "explanation": json.loads(row["safe_payload"]) if row and row["safe_payload"] else None,
    }


def history_item(row: sqlite3.Row) -> dict:
    return {"analysisId": row["id"], "createdAt": row["created_at"], "rootName": row["root_name"],
            "inputMode": row["input_mode"], "completeness": row["completeness"]}


def summary(connection: sqlite3.Connection, row: sqlite3.Row, *, ai_status: str | None = None) -> dict:
    return {
        **history_item(row), "lockfileVersion": row["lockfile_version"],
        "fileStatuses": json.loads(row["file_statuses"]), "usageContext": json.loads(row["usage_context"]),
        "diagnostics": json.loads(row["diagnostics"]), "reportId": row["report_id"],
        "versions": {"spdxList": row["spdx_list_version"], "knowledgeBase": row["knowledge_version"],
                     "ruleSet": row["rule_set_version"], "policy": row["policy_version"]},
        "aiStatus": ai_status if ai_status is not None else latest_explanation(connection, row["id"])["status"],
    }


def relation(row: sqlite3.Row) -> dict:
    return {
        "edgeId": row["id"], "parentDependencyId": row["parent_dependency_id"],
        "targetDependencyId": row["target_dependency_id"], "requestedName": row["requested_name"],
        "declaredSpec": row["declared_spec"], "kind": row["kind"], "status": row["status"],
        "reasonCode": row["reason_code"],
    }


def _evidence(row: sqlite3.Row) -> dict:
    return {
        "evidenceId": row["id"], "sourceKind": row["source_kind"], "sourceRef": row["source_ref"],
        "observedVersion": row["observed_version"], "observedAt": row["observed_at"],
        "rawDeclaration": row["raw_declaration"], "normalizedExpression": row["normalized_expression"],
        "expressionTree": json.loads(row["expression_tree"]) if row["expression_tree"] else None,
        "status": row["status"], "reasonCode": row["reason_code"],
    }


def _references(connection: sqlite3.Connection, version: str, ids: Iterable[str]) -> list[dict]:
    knowledge = SqliteKnowledgeReader(connection)
    items = []
    for section_id in ids:
        try:
            key, item = knowledge.read_section_id(version, section_id)
        except KnowledgeError:
            # Preserve the stored result and its original source IDs if a clause can no longer be read.
            continue
        items.append({
            "sectionId": item.section_id, "spdxId": key.spdx_id, "documentVersion": key.document_version,
            "sectionKey": key.section_key, "officialUrl": item.official_url, "classification": item.classification,
            "permissions": item.permissions, "conditions": item.conditions, "obligations": item.obligations,
        })
    return items


def dependencies(connection: sqlite3.Connection, row: sqlite3.Row, after: str = "", limit: int = -1) -> list[dict]:
    rows = connection.execute(
        """SELECT dependencies.*, compatibility_results.status AS technical_status,
                  rule_set_version, rules, rationale, evidence_ids, source_section_ids, obligations
           FROM dependencies JOIN compatibility_results ON dependency_id=dependencies.id
           WHERE analysis_id=? AND dependencies.id>? ORDER BY dependencies.id LIMIT ?""",
        (row["id"], after, limit),
    )
    results = []
    for record in rows:
        node_id = record["id"]
        section_ids = json.loads(record["source_section_ids"])
        evidence = connection.execute(
            "SELECT * FROM license_evidence WHERE dependency_id=? ORDER BY observed_at, id", (node_id,),
        )
        incoming = connection.execute(
            "SELECT * FROM dependency_edges WHERE analysis_id=? AND target_dependency_id=? ORDER BY id",
            (row["id"], node_id),
        )
        results.append({
            "dependencyId": node_id, "name": record["name"], "location": record["location"],
            "resolvedVersion": record["resolved_version"], "sourceKind": record["source_kind"],
            "role": record["role"], "flags": json.loads(record["flags"]), "metadataStatus": record["metadata_status"],
            "incoming": [relation(edge) for edge in incoming], "evidence": [_evidence(item) for item in evidence],
            "licenseReferences": _references(connection, row["knowledge_version"], section_ids),
            "technicalResult": {
                "status": record["technical_status"], "ruleSetVersion": record["rule_set_version"],
                "rules": json.loads(record["rules"]), "rationale": record["rationale"],
                "evidenceIds": json.loads(record["evidence_ids"]), "sourceSectionIds": section_ids,
                "obligations": json.loads(record["obligations"]),
            },
        })
    return results


def policies(connection: sqlite3.Connection, analysis_id: str, after: str = "", limit: int = -1) -> list[dict]:
    records = connection.execute(
        """SELECT dependency_id, policy_decisions.* FROM policy_decisions
           JOIN compatibility_results ON compatibility_results.id=compatibility_result_id
           JOIN dependencies ON dependencies.id=dependency_id
           WHERE analysis_id=? AND dependency_id>? ORDER BY dependency_id LIMIT ?""",
        (analysis_id, after, limit),
    )
    return [{
        "dependencyId": row["dependency_id"], "status": row["status"], "policyVersion": row["policy_version"],
        "ruleIds": json.loads(row["rule_ids"]), "rationale": row["rationale"],
        "basis": {k: v for k, v in json.loads(row["basis"]).items() if k in ("evidenceIds", "sourceSectionIds")},
    } for row in records]


def report(connection: sqlite3.Connection, row: sqlite3.Row) -> dict:
    unresolved = connection.execute(
        "SELECT * FROM dependency_edges WHERE analysis_id=? AND status='UNRESOLVED' ORDER BY id", (row["id"],),
    )
    explanation = latest_explanation(connection, row["id"])
    return {
        "reportId": row["report_id"], "createdAt": row["created_at"], "schemaVersion": row["report_version"],
        "analysis": summary(connection, row, ai_status=explanation["status"]), "dependencies": dependencies(connection, row),
        "policyDecisions": policies(connection, row["id"]),
        "unresolvedRelations": [relation(edge) for edge in unresolved],
        "explanation": explanation,
    }
