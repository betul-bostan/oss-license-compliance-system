"""Write the analyzed graph and its decisions as one immutable snapshot."""

from dataclasses import asdict
from datetime import UTC, datetime
import json
import sqlite3
from uuid import uuid4

from app.application.analyze_npm import NpmAnalysis
from app.application.assess_licenses import DependencyAssessment
from app.domain.spdx_catalog import SPDX_LIST_VERSION
from app.infrastructure.analysis_database import PROJECT_ID


def now() -> str:
    return timestamp(datetime.now(UTC))


def timestamp(value: datetime) -> str:
    return value.astimezone(UTC).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def encode(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def file_statuses(analysis: NpmAnalysis) -> list[dict]:
    return [{"file": row.file, "status": row.status, "reasonCode": row.reason_code}
            for row in analysis.file_statuses]


DIAGNOSTIC_MESSAGES = {
    "MANIFEST_SCOPE_ONLY": "Kurulu sürümler ve dolaylı kapsam doğrulanamadı.",
    "MANIFEST_NOT_VERIFIED": "Manifest uyumu doğrulanmadı.",
    "ROOT_DECLARATION_MISMATCH": "Manifest ve kilit dosyası uyuşmuyor.",
    "ROOT_DECLARATIONS_UNVERIFIED": "Kök bildirimlerinin bir bölümü doğrulanamadı.",
    "LICENSE_EVIDENCE_CONFLICT": "Lisans kanıtları çelişiyor.",
}


def _diagnostics(analysis: NpmAnalysis, node_ids: dict[str, str]) -> list[dict]:
    result = []
    for row in analysis.diagnostics:
        data = {"code": row.code, "message": DIAGNOSTIC_MESSAGES.get(row.code, "Analiz kapsamı için kayıtlı uyarı.")}
        if row.file:
            data["file"] = row.file
        if row.node_key in node_ids:
            data["dependencyId"] = node_ids[row.node_key]
        result.append(data)
    return result


def _write_decisions(
    connection: sqlite3.Connection, dep_id: str, assessment: DependencyAssessment, evidence: dict[str, str],
) -> None:
    technical, policy = assessment.technical, assessment.policy
    rule_details = []
    for rule in technical.rule_ids:
        candidates = [item for item in technical.alternatives if rule in item.rule_ids]
        picked = technical.alternatives[technical.selected_path] if technical.selected_path is not None else None
        source = picked if picked in candidates else next(iter(candidates), None)
        direction = " → ".join((" AND ".join(source.source), " AND ".join(source.target))) if source else ""
        rule_details.append({"ruleId": rule, "direction": direction})
    reason = technical.rationale
    if technical.selected_versions:
        reason += " Seçilen sürüm " + ", ".join(technical.selected_versions) + "."
    if len(technical.alternatives) > 1:
        reason += " Alternatifler " + ", ".join(
            f"{' AND '.join(a.source)} → {' AND '.join(a.target)} ({a.status}, {a.reason_code})"
            for a in technical.alternatives
        ) + "."
    result_id = str(uuid4())
    connection.execute(
        "INSERT INTO compatibility_results VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (result_id, dep_id, technical.status, technical.rule_set_version, encode(rule_details), reason,
         encode([evidence[ref] for ref in technical.evidence_refs if ref in evidence]),
         encode(technical.source_section_ids),
         encode([{"action": item.action, "sectionId": item.section_id, "fulfillmentStatus": item.fulfillment_status,
                  "fulfillmentEvidenceRef": item.fulfillment_evidence_ref} for item in technical.obligations])),
    )
    connection.execute(
        "INSERT INTO policy_decisions VALUES (?, ?, ?, ?, ?, ?, ?)",
        (str(uuid4()), result_id, policy.status, policy.policy_version, encode(policy.rule_ids), policy.rationale,
         encode({"evidenceIds": [evidence[ref] for ref in policy.evidence_refs if ref in evidence],
                 "sourceSectionIds": policy.source_section_ids, "policySources": policy.policy_sources})),
    )


def save_analysis(
    connection: sqlite3.Connection, analysis: NpmAnalysis, assessments: tuple[DependencyAssessment, ...],
    usage: dict, *, knowledge_version: str, rule_version: str, policy_version: str, duration_ms: int,
) -> str:
    analysis_id, report_id, created = str(uuid4()), str(uuid4()), now()
    dependencies = analysis.inventory.dependencies
    ids = {node.node_key: str(uuid4()) for node in dependencies}
    decisions = {row.node_key: row for row in assessments}
    if ids.keys() != decisions.keys() or len(ids) != len(dependencies) or len(decisions) != len(assessments):
        raise ValueError("Analysis nodes and decisions do not match")
    with connection:
        connection.execute("BEGIN")
        connection.execute(
            "INSERT INTO analyses VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (analysis_id, PROJECT_ID, created, analysis.root_name, analysis.input_mode, analysis.completeness,
             analysis.lockfile_version, encode(file_statuses(analysis)), encode(usage), encode(_diagnostics(analysis, ids)),
             SPDX_LIST_VERSION, knowledge_version, rule_version, policy_version, duration_ms),
        )
        for node in dependencies:
            dep_id = ids[node.node_key]
            connection.execute(
                "INSERT INTO dependencies VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (dep_id, analysis_id, node.node_key, node.name, node.location, node.resolved_version,
                 node.source_kind, node.role, encode(node.flags), node.metadata_status),
            )
            evidence = {}
            for item in node.license_evidence:
                evidence_id = str(uuid4())
                evidence[item.source_ref] = evidence_id
                connection.execute(
                    "INSERT INTO license_evidence VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (evidence_id, dep_id, item.source_kind, item.source_ref, item.observed_version,
                     timestamp(item.observed_at), item.raw_declaration, item.normalized_expression,
                     encode(item.expression_tree) if item.expression_tree is not None else None, item.status, item.reason_code),
                )
            _write_decisions(connection, dep_id, decisions[node.node_key], evidence)
        for edge in analysis.inventory.relations:
            connection.execute(
                "INSERT INTO dependency_edges VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (str(uuid4()), analysis_id, ids[edge.parent_key] if edge.parent_key else None,
                 ids[edge.target_key] if edge.target_key else None, edge.requested_name, edge.declared_spec,
                 edge.kind, edge.status, edge.reason_code),
            )
        connection.execute("INSERT INTO reports VALUES (?, ?, ?, ?)", (report_id, analysis_id, "0.1", created))
    return analysis_id
