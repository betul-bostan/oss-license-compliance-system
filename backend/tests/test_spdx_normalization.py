from datetime import UTC, datetime

import pytest

from app.application.analyze_npm import analyze_npm
from app.domain.license_evidence import LicenseEvidence, evidence_conflicts, normalize_evidence
from app.domain.spdx_normalization import normalize_license
from app.domain.spdx_parser import SpdxLimits

MIT_TEXT = """Copyright (c) 2026 Example Holder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

NRM_CASES = [
    pytest.param("MIT", "NORMALIZED", "MIT", None, id="NRM-001"),
    pytest.param("mIt", "NORMALIZED", "MIT", None, id="NRM-002"),
    pytest.param("Apache License, Version 2.0", "AMBIGUOUS", None, "NAME_MATCH_CANDIDATE", id="NRM-003"),
    pytest.param("MIT OR BSD-3-Clause", "NORMALIZED", "MIT OR BSD-3-Clause", None, id="NRM-004"),
    pytest.param("MIT AND Apache-2.0", "NORMALIZED", "MIT AND Apache-2.0", None, id="NRM-005"),
    pytest.param("(MIT OR BSD-3-Clause) AND Apache-2.0", "NORMALIZED", "(MIT OR BSD-3-Clause) AND Apache-2.0", None, id="NRM-006"),
    pytest.param("MIT OR BSD-3-Clause AND Apache-2.0", "NORMALIZED", "MIT OR BSD-3-Clause AND Apache-2.0", None, id="NRM-007"),
    pytest.param("MIT or Apache-2.0", "NORMALIZED", "MIT OR Apache-2.0", None, id="NRM-008"),
    pytest.param("MIT Or Apache-2.0", "INVALID", None, "OPERATOR_CASE", id="NRM-009"),
    pytest.param("GPL-2.0-only WITH linux-syscall-note", "NORMALIZED", "GPL-2.0-only WITH Linux-syscall-note", None, id="NRM-010"),
    pytest.param("(MIT OR BSD-3-Clause) WITH Linux-syscall-note", "INVALID", None, "EXPECTED_END", id="NRM-011"),
    pytest.param("CDDL-1.0+", "UNSUPPORTED", "CDDL-1.0+", "OUTSIDE_KNOWLEDGE_SCOPE", id="NRM-012"),
    pytest.param("CDDL-1.0 +", "INVALID", None, "INVALID_VERSION_SUFFIX", id="NRM-013"),
    pytest.param("GPL-2.0", "NORMALIZED", "GPL-2.0-only", None, id="NRM-014"),
    pytest.param("GPL-2.0+", "NORMALIZED", "GPL-2.0-or-later", None, id="NRM-015"),
    pytest.param("BSD License", "AMBIGUOUS", None, "LICENSE_FAMILY_ONLY", id="NRM-016"),
    pytest.param("GNU GPL", "AMBIGUOUS", None, "LICENSE_FAMILY_ONLY", id="NRM-017"),
    pytest.param("MIT AND", "INVALID", None, "EXPECTED_IDENTIFIER", id="NRM-021"),
    pytest.param("(MIT OR Apache-2.0", "INVALID", None, "EXPECTED_CLOSE_PAREN", id="NRM-022"),
    pytest.param("", "MISSING", None, "EMPTY_DECLARATION", id="NRM-024"),
]


@pytest.mark.parametrize(("raw", "status", "canonical", "reason"), NRM_CASES)
def test_nrm_catalog_cases(raw: str, status: str, canonical: str | None, reason: str | None) -> None:
    result = normalize_license(raw)
    assert result.raw_declaration == raw
    assert result.list_version == "3.29.0"
    assert (result.status, result.normalized_expression, result.reason_code) == (status, canonical, reason)
    tree = result.expression_tree
    if status == "INVALID":
        assert tree is None and result.error_position is not None
    if reason == "NAME_MATCH_CANDIDATE":
        assert result.candidate_id == "Apache-2.0"
    if raw == "CDDL-1.0+":
        assert tree["root"]["orLater"] is True
        assert result.in_spdx_list is True
    if raw in {"GPL-2.0", "GPL-2.0+"}:
        assert tree["legacyAliases"] == [{"original": raw, "replacement": canonical}]
        assert "orLater" not in tree["root"]
    if raw == "MIT or Apache-2.0":
        assert normalize_license(raw, profile="SPDX-2.3.1").status == "INVALID"


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("MIT OR BSD-3-Clause", {"kind":"OR", "children":[{"kind":"LICENSE", "id":"MIT"}, {"kind":"LICENSE", "id":"BSD-3-Clause"}]}),
        ("MIT AND Apache-2.0", {"kind":"AND", "children":[{"kind":"LICENSE", "id":"MIT"}, {"kind":"LICENSE", "id":"Apache-2.0"}]}),
        ("(MIT OR BSD-3-Clause) AND Apache-2.0", {
            "kind":"AND", "children":[
                {"kind":"OR", "children":[{"kind":"LICENSE", "id":"MIT"}, {"kind":"LICENSE", "id":"BSD-3-Clause"}]},
                {"kind":"LICENSE", "id":"Apache-2.0"},
            ],
        }),
        ("MIT OR BSD-3-Clause AND Apache-2.0", {
            "kind":"OR", "children":[
                {"kind":"LICENSE", "id":"MIT"},
                {"kind":"AND", "children":[{"kind":"LICENSE", "id":"BSD-3-Clause"}, {"kind":"LICENSE", "id":"Apache-2.0"}]},
            ],
        }),
        ("GPL-2.0-only WITH linux-syscall-note", {
            "kind":"WITH", "license":{"kind":"LICENSE", "id":"GPL-2.0-only"},
            "addition":{"kind":"EXCEPTION", "id":"Linux-syscall-note"},
        }),
    ],
)
def test_expected_ast_shape(raw: str, expected: dict) -> None:
    result = normalize_license(raw)
    assert result.expression_tree == {"profile":"SPDX-3.0.1", "method":"SPDX_EXPRESSION", "root":expected}


@pytest.mark.parametrize(
    ("raw", "root", "reason"),
    [
        pytest.param(
            "LicenseRef-PartnerTerms", {"kind":"LICENSE_REF", "reference":"PartnerTerms"},
            "LICENSE_REF_UNRESOLVED", id="NRM-018",
        ),
        pytest.param(
            "DocumentRef-Partner:LicenseRef-Terms", {"kind":"LICENSE_REF", "reference":"Terms", "document":"Partner"},
            "LICENSE_REF_UNRESOLVED", id="NRM-019",
        ),
        pytest.param(
            "MIT WITH AdditionRef-LocalTerms",
            {"kind":"WITH", "license":{"kind":"LICENSE", "id":"MIT"}, "addition":{"kind":"ADDITION_REF", "reference":"LocalTerms"}},
            "ADDITION_REF_UNRESOLVED", id="NRM-020",
        ),
    ],
)
def test_nrm_reference_evidence_requires_review(raw: str, root: dict, reason: str) -> None:
    result = normalize_license(raw)
    assert result.raw_declaration == raw
    assert result.status == "UNSUPPORTED" and result.reason_code == reason
    assert result.normalized_expression is None
    assert result.expression_tree["root"] == root
    if reason == "ADDITION_REF_UNRESOLVED":
        assert normalize_license(raw, profile="SPDX-2.3.1").status == "INVALID"


@pytest.mark.parametrize("manifest_declaration", [pytest.param("MIT", id="NRM-023"), "mIt"])
def test_preserves_separate_conflicting_evidence(manifest_declaration: str) -> None:
    at = datetime.now(UTC)
    items = (
        LicenseEvidence("MANIFEST", "package.json.license", "1.0.0", at, manifest_declaration),
        LicenseEvidence("LOCKFILE", "packages[node_modules/a].license", "1.0.0", at, "Apache-2.0"),
    )
    evidence = tuple(normalize_evidence(item, SpdxLimits()) for item in items)
    assert evidence_conflicts(evidence)
    assert [item.raw_declaration for item in evidence] == [manifest_declaration, "Apache-2.0"]
    assert [item.normalized_expression for item in evidence] == ["MIT", "Apache-2.0"]
    assert evidence[0].source_ref != evidence[1].source_ref
    same = LicenseEvidence("REGISTRY", "registry example", "1.0.0", at, "MIT")
    assert not evidence_conflicts((evidence[0], normalize_evidence(same, SpdxLimits())))


@pytest.mark.parametrize(
    "text",
    [
        pytest.param(MIT_TEXT, id="NRM-025"),
        pytest.param(MIT_TEXT + "\nCommercial use is prohibited.\n", id="NRM-026"),
    ],
)
def test_nrm_full_text_is_retained_for_future_matching(text: str) -> None:
    result = normalize_license(text, full_text=True)
    assert result.raw_declaration == text
    assert (result.status, result.normalized_expression, result.reason_code) == (
        "UNSUPPORTED", None, "FULL_TEXT_MATCH_NOT_PERFORMED",
    )


@pytest.mark.parametrize(
    ("raw", "limits", "reason"),
    [
        ("MIT OR MIT", SpdxLimits(max_length=5), "EXPRESSION_LENGTH_LIMIT"),
        ("MIT OR MIT", SpdxLimits(max_tokens=2), "TOKEN_LIMIT"),
        ("((MIT))", SpdxLimits(max_depth=1), "PARENTHESIS_LIMIT"),
        ("MIT WITH(Linux-syscall-note)", SpdxLimits(), "OPERATOR_SEPARATOR"),
        ("MIT+AND Apache-2.0", SpdxLimits(), "OPERATOR_SEPARATOR"),
        ("LicenseRef-X+", SpdxLimits(), "INVALID_VERSION_SUFFIX"),
        ("licenseref-X", SpdxLimits(), "INVALID_REFERENCE"),
        ("MIT WITH Apache-2.0", SpdxLimits(), "LICENSE_IN_EXCEPTION_POSITION"),
    ],
)
def test_bounds_and_invalid_operators(raw: str, limits: SpdxLimits, reason: str) -> None:
    result = normalize_license(raw, limits=limits)
    assert result.status == "INVALID" and result.reason_code == reason
    assert result.expression_tree is None


def test_redaction_and_unknown_status_do_not_create_expressions() -> None:
    cases = [
        ("https://user:placeholder@local.invalid/license", "REDACTED", "SENSITIVE_DECLARATION"),
        ("Unknown-Identifier-123", "UNSUPPORTED", "UNKNOWN_LICENSE_ID"),
        ("GPL-1.0", "UNSUPPORTED", "DEPRECATED_LICENSE_ID"),
        ("NONE", "MISSING", "DECLARED_NONE"),
        ("NOASSERTION", "MISSING", "DECLARED_NOASSERTION"),
    ]
    for raw, status, reason in cases:
        result = normalize_license(raw)
        assert (result.status, result.reason_code) == (status, reason)
    assert normalize_license(cases[0][0]).raw_declaration is None
    assert normalize_license("Unknown-Identifier-123").normalized_expression is None


def test_environment_limits_apply_to_locked_license_evidence(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OSS_MAX_SPDX_TOKENS", "2")
    lock = b'''{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{
      "version":"1.0.0","license":"MIT OR Apache-2.0"}}}'''
    node, = analyze_npm(None, lock).inventory.dependencies
    evidence, = node.license_evidence
    assert (evidence.status, evidence.reason_code, evidence.expression_tree) == ("INVALID", "TOKEN_LIMIT", None)


def test_root_license_is_retained_without_attributing_it_to_a_dependency() -> None:
    manifest = b'{"name":"root","version":"1.0.0","license":"MIT","dependencies":{"a":"1.0.0"}}'
    lock = b'''{"lockfileVersion":3,"packages":{
      "":{"name":"root","version":"1.0.0","license":"Apache-2.0","dependencies":{"a":"1.0.0"}},
      "node_modules/a":{"version":"1.0.0"}}}'''
    analysis = analyze_npm(manifest, lock)
    assert [item.normalized_expression for item in analysis.root_license_evidence] == ["MIT", "Apache-2.0"]
    assert any(item.code == "LICENSE_EVIDENCE_CONFLICT" and item.node_key is None for item in analysis.diagnostics)
    node, = analysis.inventory.dependencies
    evidence, = node.license_evidence
    assert evidence.status == "MISSING" and evidence.raw_declaration is None
