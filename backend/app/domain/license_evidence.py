from collections.abc import Iterable
from dataclasses import dataclass, field, replace
from datetime import datetime
from typing import Literal

from app.domain.spdx_normalization import LicenseStatus, Node, normalize_license
from app.domain.spdx_parser import SpdxLimits

EvidenceSource = Literal["MANIFEST", "LOCKFILE", "REGISTRY"]


@dataclass(frozen=True, slots=True)
class LicenseEvidence:
    source_kind: EvidenceSource
    source_ref: str
    observed_version: str | None
    observed_at: datetime = field(compare=False)
    raw_declaration: str | None

    normalized_expression: str | None = None
    expression_tree: Node | None = None
    status: LicenseStatus = "MISSING"
    reason_code: str | None = None
    candidate_id: str | None = None
    error_position: int | None = None
    in_spdx_list: bool | None = None


def normalize_evidence(evidence: LicenseEvidence, limits: SpdxLimits) -> LicenseEvidence:
    result = normalize_license(evidence.raw_declaration, limits=limits)
    return replace(
        evidence, raw_declaration=result.raw_declaration, status=result.status,
        reason_code=result.reason_code, normalized_expression=result.normalized_expression,
        expression_tree=result.expression_tree, candidate_id=result.candidate_id,
        error_position=result.error_position, in_spdx_list=result.in_spdx_list,
    )


def evidence_conflicts(items: Iterable[LicenseEvidence]) -> bool:
    declarations = {
        item.normalized_expression or item.raw_declaration.strip()
        for item in items
        if item.raw_declaration and item.raw_declaration.strip() and item.status != "MISSING"
    }
    return len(declarations) > 1
