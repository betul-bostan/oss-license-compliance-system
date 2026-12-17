from contextlib import closing
from dataclasses import replace
import csv
import json
from pathlib import Path
import sqlite3

import pytest

from app.application.analyze_npm import analyze_npm
from app.application.assess_licenses import assess_analysis
from app.domain.compatibility import CompatibilityEngine
from app.domain.decision_models import Check, Condition, Duty, Fulfillment
from app.domain.institution_policy import EXAMPLE_POLICY, EXAMPLE_SCOPE, PolicyPack, PolicyRule, evaluate_policy
from app.domain.spdx_normalization import normalize_license
from app.domain.technical_rules import MIT_NOTICE, GPL3_SOURCE, RAG_RULES, RULES
from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader, install_knowledge, open_bundled_knowledge

SOURCE = {"integration": "COMBINED", "distribution": ("DISTRIBUTED",), "distribution_form": "SOURCE"}
BINARY = {**SOURCE, "distribution_form": "BINARY"}
NETWORK = {"distribution": ("NETWORK_ACCESS",), "network_interaction": True}
PROPRIETARY = "LicenseRef-Proprietary"
LGPL = {**BINARY, "proprietary_target": True, "library_scope_verified": True,
        "relink_route": "SHARED_LIBRARY", "relink_path_available": True, "reverse_engineering_allowed": True}
MPL = {**SOURCE, "mpl_larger_work": True, "mpl_exhibit_b": False, "mpl_legacy_only": False}


@pytest.fixture
def engine():
    with open_bundled_knowledge() as knowledge:
        yield CompatibilityEngine(knowledge, RULES)


def assess(engine, source, target, facts, *, policy=EXAMPLE_POLICY, proofs=None, package_version="1.0.0"):
    lock = {
        "lockfileVersion": 3, "packages": {"": {}, "node_modules/a": {"license": source}},
    }
    if package_version:
        lock["packages"]["node_modules/a"]["version"] = package_version
    analysis = analyze_npm(None, json.dumps(lock).encode())
    result, = assess_analysis(analysis, target, facts, engine, policy, policy_scope=EXAMPLE_SCOPE, proofs=proofs)
    return result


with (Path(__file__).parent / "fixtures/rule-reference-v1.csv").open(newline="") as stream:
    REFERENCE = {row["case"]: row for row in csv.DictReader(stream)}


@pytest.fixture(scope="module")
def active_engine():
    with closing(sqlite3.connect(":memory:")) as db:
        install_knowledge(db, version=RAG_RULES.knowledge_version)
        db.execute("PRAGMA query_only = ON")
        yield CompatibilityEngine(SqliteKnowledgeReader(db), RAG_RULES)


def check_reference(engine, case, source, target, facts):
    expected = REFERENCE[case]
    result = assess(engine, source, target, facts)
    technical = result.technical
    assert (technical.status, result.policy.status) == (expected["technical"], expected["policy"])
    assert result.policy.policy_version == "POL-EX-001@0.1"
    assert technical.knowledge_version == "kb-1.1.0"
    assert technical.rule_set_version == "compatibility-1.0.1"
    sections = set()
    for identifier in technical.source_section_ids:
        key, section = engine.reader.read_section_id(technical.knowledge_version, identifier)
        assert section.section_id == identifier
        sections.add(f"{key.spdx_id}:{key.section_key}")
    assert set(expected["required_sections"].split()) <= sections
    if expected["technical"] == "UNKNOWN":
        assert technical.reason_code and not technical.rule_ids


@pytest.mark.parametrize("case,verified", [("EXC-001", False), ("EXC-002", True)])
def test_exception_requires_explicit_scope(active_engine, case, verified):
    facts = {"integration": "INDEPENDENT", "distribution": ("INTERNAL",), "proprietary_target": True}
    if verified:
        facts["syscall_scope_verified"] = True
    check_reference(active_engine, case, "GPL-2.0-only WITH Linux-syscall-note", PROPRIETARY, facts)


@pytest.mark.parametrize(
    ("source", "target", "facts", "technical", "policy"),
    [
        pytest.param("MIT", "GPL-3.0-only", SOURCE, "CONDITIONAL", "REVIEW", id="CMP-001"),
        pytest.param("MIT", "Apache-2.0", {**SOURCE, "contribution_authorized": True}, "CONDITIONAL", "REVIEW", id="CMP-002"),
        pytest.param("Apache-2.0", "GPL-3.0-only", {**BINARY, "apache_notice": True}, "CONDITIONAL", "REVIEW", id="CMP-003"),
        pytest.param("Apache-2.0", "GPL-2.0-only", {**SOURCE, "separate_permission": False}, "INCOMPATIBLE", "DENY", id="CMP-004"),
        pytest.param("GPL-2.0-only", "GPL-3.0-only", {**SOURCE, "separate_permission": False}, "INCOMPATIBLE", "DENY", id="CMP-005"),
        pytest.param("GPL-2.0-or-later", "GPL-3.0-only", {**SOURCE, "all_v3_eligible": True}, "CONDITIONAL", "REVIEW", id="CMP-006"),
        pytest.param("GPL-3.0-only", "MIT", {**SOURCE, "separate_permission": False}, "INCOMPATIBLE", "DENY", id="CMP-007"),
        pytest.param("LGPL-2.1-only", PROPRIETARY, LGPL, "CONDITIONAL", "REVIEW", id="CMP-008"),
        pytest.param("MPL-2.0", PROPRIETARY, {**MPL, "separate_files_verified": True, "proprietary_target": True}, "CONDITIONAL", "REVIEW", id="CMP-009"),
        pytest.param("MPL-2.0", "GPL-3.0-only", MPL, "CONDITIONAL", "REVIEW", id="CMP-010"),
        pytest.param("AGPL-3.0-only", "AGPL-3.0-only", {**NETWORK, "modified": True}, "CONDITIONAL", "REVIEW", id="CMP-011"),
        pytest.param("MIT", "GPL-3.0-only", {**SOURCE, "integration": "INDEPENDENT", "package_scope_verified": True}, "COMPATIBLE", "REVIEW", id="CMP-012"),
        pytest.param("GPL", "GPL-3.0-only", SOURCE, "UNKNOWN", "REVIEW", id="CMP-013"),
    ],
)
def test_cmp_scenarios(engine, active_engine, request, source, target, facts, technical, policy) -> None:
    check_reference(active_engine, request.node.callspec.id, source, target, facts)
    result = assess(engine, source, target, facts)
    assert result.technical.status == technical and result.policy.status == policy
    assert result.technical.rule_set_version == RULES.rule_set_version
    assert result.policy.policy_version == EXAMPLE_POLICY.policy_version
    if technical == "UNKNOWN":
        assert result.technical.reason_code == "LICENSE_EVIDENCE_UNVERIFIED"
    else:
        assert any(key.startswith(request.node.callspec.id) for key in result.technical.rule_ids)
        assert result.technical.source_section_ids
        if technical == "CONDITIONAL":
            assert result.technical.obligations
    if request.node.callspec.id == "CMP-006":
        assert result.technical.selected_versions == ("GPL-3.0-only",)


@pytest.mark.parametrize(
    ("source", "target", "facts"),
    [
        ("GPL-3.0-only", "Apache-2.0", SOURCE),
        ("MIT", "GPL-3.0-only", {"distribution": ("DISTRIBUTED",)}),
        ("GPL-2.0-or-later", "GPL-3.0-only", SOURCE),
        ("GPL-2.0-only+", "GPL-3.0-only", {**SOURCE, "all_v3_eligible": True}),
        ("Apache-2.0", "GPL-2.0-only", {**SOURCE, "integration": "INDEPENDENT", "separate_permission": False}),
        ("GPL-2.0-only", "GPL-3.0-only", {**SOURCE, "separate_permission": True}),
        ("MIT", "GPL-3.0-only", {**SOURCE, "distribution": ("DISTRIBUTED", "INTERNAL")}),
        ("MPL-2.0", "GPL-3.0-only", {**SOURCE, "mpl_larger_work": True}),
        ("AGPL-3.0-only", "AGPL-3.0-only", NETWORK),
        ("AGPL-3.0-only", "AGPL-3.0-only", {**NETWORK, "modified": True, "distribution": ("DISTRIBUTED", "NETWORK_ACCESS")}),
    ],
)
def test_missing_or_wrong_context_never_produces_allow(engine, source, target, facts) -> None:
    result = assess(engine, source, target, facts)
    assert (result.technical.status, result.policy.status) == ("UNKNOWN", "REVIEW")


def test_or_selects_verified_branch_and_preserves_rejected_branch_reason(engine) -> None:
    result = assess(engine, "GPL-2.0-only OR MIT", "GPL-3.0-only", {**SOURCE, "separate_permission": False})
    item = result.technical
    assert item.selected_path == 1
    assert item.alternatives[0].status == "INCOMPATIBLE"
    assert item.alternatives[0].rule_ids == ("CMP-005",)
    assert item.alternatives[0].source_section_ids
    assert item.alternatives[1].status == "CONDITIONAL"
    assert item.rule_ids == ("CMP-001",)
    assert "dal sırası" in item.rationale


def test_or_target_selection_ties_use_original_order(engine) -> None:
    result = assess(engine, "MIT", "Apache-2.0 OR GPL-3.0-only", {**SOURCE, "contribution_authorized": True})
    assert result.technical.selected_path == 0
    assert result.technical.rule_ids == ("CMP-002",)
    assert result.technical.alternatives[1].rule_ids == ("CMP-001",)


def test_and_requires_joint_terms_and_keeps_both_duties(engine) -> None:
    facts = {**BINARY, "apache_notice": True}
    assert assess(engine, "MIT AND Apache-2.0", "GPL-3.0-only", facts).technical.status == "UNKNOWN"
    result = assess(engine, "MIT AND Apache-2.0", "GPL-3.0-only", {**facts, "joint_terms_verified": True})
    assert result.technical.rule_ids == ("CMP-001", "CMP-003")
    actions = {item.action for item in result.technical.obligations}
    assert {"KEEP_MIT_NOTICE", "KEEP_APACHE_NOTICE", "PROVIDE_GPL_SOURCE"} <= actions
    assert result.policy.status == "REVIEW"


def test_and_keeps_necessary_incompatibility(engine) -> None:
    result = assess(engine, "MIT AND GPL-2.0-only", "GPL-3.0-only", {**SOURCE, "separate_permission": False})
    assert result.technical.status == "INCOMPATIBLE"
    assert result.policy.status == "DENY"


def test_with_only_evaluates_documented_exception_with_scope(engine) -> None:
    facts = {"integration": "INDEPENDENT", "distribution": ("INTERNAL",), "proprietary_target": True}
    source = "GPL-2.0-only WITH Linux-syscall-note"
    assert assess(engine, source, PROPRIETARY, facts).technical.status == "UNKNOWN"
    known = assess(engine, source, PROPRIETARY, {**facts, "syscall_scope_verified": True})
    assert known.technical.status == "COMPATIBLE" and known.technical.rule_ids == ("RULE-LINUX-SYSCALL",)
    unresolved = assess(engine, "GPL-2.0-only WITH AdditionRef-Special", "GPL-3.0-only", SOURCE)
    assert unresolved.technical.status == "UNKNOWN"


def test_mpl_exhibit_b_blocks_secondary_route(engine) -> None:
    result = assess(engine, "MPL-2.0", "GPL-3.0-only", {**MPL, "mpl_exhibit_b": True})
    assert (result.technical.status, result.technical.rule_ids) == ("INCOMPATIBLE", ("CMP-010-BLOCKED",))


def test_lgpl3_static_and_installation_obligations(engine) -> None:
    result = assess(engine, "LGPL-3.0-only", PROPRIETARY, {
        **LGPL, "relink_route": "STATIC_MATERIAL", "installation_info_required": True,
    })
    actions = {item.action for item in result.technical.obligations}
    assert {"PROVIDE_RELINK_MATERIAL", "PROVIDE_INSTALLATION_INFORMATION"} <= actions
    assert result.technical.status == "CONDITIONAL"


def test_agpl_unmodified_has_no_network_source_duty(engine) -> None:
    result = assess(engine, "AGPL-3.0-only", "AGPL-3.0-only", {**NETWORK, "modified": False})
    assert result.technical.status == "COMPATIBLE"
    assert not result.technical.obligations


def test_policy_allow_requires_every_verified_fulfillment(engine) -> None:
    pending = assess(engine, "MIT", "GPL-3.0-only", SOURCE)
    all_proofs = tuple(Fulfillment(item.action, item.section_id, "verified-review", True)
                       for item in pending.technical.obligations)
    complete = assess(engine, "MIT", "GPL-3.0-only", SOURCE, proofs={"lock:node_modules/a": all_proofs})
    assert complete.policy.status == "ALLOW" and complete.technical.status == "CONDITIONAL"
    partial = assess(engine, "MIT", "GPL-3.0-only", SOURCE, proofs={"lock:node_modules/a": all_proofs[:1]})
    assert partial.policy.status == "REVIEW"
    assert partial.policy.reason_code == "FULFILLMENT_UNVERIFIED"


def test_independent_policy_ban_preserves_unknown_technical_result(engine) -> None:
    ban = PolicyRule("BAN-EXAMPLE", EXAMPLE_SCOPE, "DENY", "Verified example restriction.", "policy/section-1",
                     Condition("ALL", (Check("distribution", "NETWORK_ACCESS", "CONTAINS"),)))
    result = assess(engine, "GPL", "GPL-3.0-only", NETWORK, policy=PolicyPack("institution-2", (ban,)))
    assert result.technical.status == "UNKNOWN" and result.policy.status == "DENY"
    assert result.policy.policy_sources == ("policy/section-1",)
    wrong_scope = evaluate_policy(result.technical, PolicyPack("institution-2", (ban,)), NETWORK, scope="OTHER")
    assert wrong_scope.status == "REVIEW"


def test_no_allow_with_manifest_only_or_conflicting_package_evidence(engine) -> None:
    unresolved = assess(engine, "MIT", "GPL-3.0-only", SOURCE, package_version=None)
    assert unresolved.policy.status == "REVIEW"
    lock = b'{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{"version":"1.0.0","license":"MIT"}}}'
    analysis = analyze_npm(None, lock)
    node, = analysis.inventory.dependencies
    evidence, = node.license_evidence
    mismatch = replace(evidence, source_kind="REGISTRY", raw_declaration="GPL-2.0-only", normalized_expression="GPL-2.0-only")
    inventory = replace(analysis.inventory, dependencies=(replace(node, license_evidence=(evidence, mismatch)),))
    result, = assess_analysis(replace(analysis, inventory=inventory), "GPL-3.0-only", SOURCE, engine, EXAMPLE_POLICY,
                              policy_scope=EXAMPLE_SCOPE)
    assert result.technical.reason_code == "LICENSE_EVIDENCE_CONFLICT"
    assert result.policy.status == "REVIEW"


def test_corrupt_and_missing_required_source_make_rule_unknown() -> None:
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        engine = CompatibilityEngine(SqliteKnowledgeReader(connection), RULES)
        connection.execute("UPDATE license_sections SET passage = 'changed' WHERE section_key = 'permission-notice'")
        corrupt = assess(engine, "MIT", "GPL-3.0-only", SOURCE)
        assert corrupt.technical.reason_code == "SOURCE_INTEGRITY_MISMATCH" and corrupt.policy.status == "REVIEW"
        connection.execute("DELETE FROM license_sections WHERE section_key = 'permission-notice'")
        missing = assess(engine, "MIT", "GPL-3.0-only", SOURCE)
        assert missing.technical.reason_code == "SOURCE_MISSING" and not missing.technical.source_section_ids


def test_priorities_and_tie_conflicts_fail_closed(engine) -> None:
    rule = RULES.rules[0]
    more_specific = replace(rule, rule_id="PRIORITY-1", priority=200, outcome="INCOMPATIBLE",
                            condition=Condition("ALL", (*rule.condition.terms, Check("modified", True))))
    specialized = CompatibilityEngine(engine.reader, replace(RULES, rules=(rule, more_specific)))
    assert assess(specialized, "MIT", "GPL-3.0-only", SOURCE).technical.reason_code == "HIGHER_RULE_UNVERIFIED"
    assert assess(specialized, "MIT", "GPL-3.0-only", {**SOURCE, "modified": False}).technical.status == "CONDITIONAL"
    tied = CompatibilityEngine(engine.reader, replace(RULES, rules=(rule, replace(more_specific, priority=100))))
    assert assess(tied, "MIT", "GPL-3.0-only", {**SOURCE, "modified": True}).technical.reason_code == "RULE_CONFLICT"


def test_and_detects_incompatible_obligations(engine) -> None:
    mit = replace(RULES.rules[0], duties=(Duty("A", MIT_NOTICE, conflicts_with=("B",)),))
    apache = replace(RULES.rules[2], duties=(Duty("B", GPL3_SOURCE),))
    custom = CompatibilityEngine(engine.reader, replace(RULES, rules=(mit, apache)))
    result = assess(custom, "MIT AND Apache-2.0", "GPL-3.0-only", {**SOURCE, "joint_terms_verified": True})
    assert result.technical.reason_code == "OBLIGATION_CONFLICT" and result.policy.status == "DENY"


def test_path_and_spdx_version_caps_fail_closed(engine) -> None:
    limited = CompatibilityEngine(engine.reader, RULES, max_paths=1)
    assert assess(limited, "MIT OR Apache-2.0", "GPL-3.0-only", SOURCE).technical.reason_code == "PATH_LIMIT"
    outdated = CompatibilityEngine(engine.reader, replace(RULES, spdx_list_version="unknown"))
    assert assess(outdated, "MIT", "GPL-3.0-only", SOURCE).technical.reason_code == "SPDX_VERSION_MISMATCH"


def test_apache_notice_requires_its_own_context_evidence(engine) -> None:
    for indicator in (True, False, None):
        facts = BINARY if indicator is None else {**BINARY, "apache_notice": indicator}
        result = assess(engine, "Apache-2.0", "GPL-3.0-only", facts)
        assert result.technical.status == "CONDITIONAL"
        notice = [item for item in result.technical.obligations if item.action == "KEEP_APACHE_NOTICE"]
        assert len(notice) == int(indicator is not False)
        if notice:
            assert notice[0].trigger_pending is (indicator is None)
        assert result.policy.status == "REVIEW"


def test_policy_change_does_not_rewrite_technical_decision(engine) -> None:
    result = assess(engine, "GPL-2.0-only", "GPL-3.0-only", {**SOURCE, "separate_permission": False})
    reviewed = evaluate_policy(result.technical, PolicyPack("review-only-2", ()), SOURCE, scope=EXAMPLE_SCOPE)
    assert result.policy.status == "DENY" and reviewed.status == "REVIEW"
    assert result.technical.status == "INCOMPATIBLE" and result.technical.rule_ids == ("CMP-005",)
