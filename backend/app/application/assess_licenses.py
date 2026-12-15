"""Assess existing npm inventory without network calls or decision mutation."""

from collections.abc import Mapping
from dataclasses import dataclass

from app.application.analyze_npm import NpmAnalysis
from app.domain.compatibility import CompatibilityEngine, TechnicalResult
from app.domain.decision_models import Facts, Fulfillment
from app.domain.institution_policy import PolicyDecision, PolicyPack, evaluate_policy
from app.domain.license_evidence import evidence_conflicts
from app.domain.npm_inventory import Dependency
from app.domain.spdx_normalization import NormalizedLicense, normalize_license


@dataclass(frozen=True, slots=True)
class DependencyAssessment:
    node_key: str
    technical: TechnicalResult
    policy: PolicyDecision


def assess_dependency(
    node: Dependency, target: NormalizedLicense, facts: Facts,
    engine: CompatibilityEngine, policy: PolicyPack, *, policy_scope: str,
    proofs: tuple[Fulfillment, ...] = (),
) -> DependencyAssessment:
    refs = tuple(dict.fromkeys(item.source_ref for item in node.license_evidence))
    if not node.resolved_version:
        technical = engine.unknown("PACKAGE_VERSION_UNVERIFIED", "Paketin kilitli sürümü doğrulanmadı.", refs)
    elif evidence_conflicts(node.license_evidence):
        technical = engine.unknown("LICENSE_EVIDENCE_CONFLICT", "Lisans beyanları çelişiyor.", refs)
    else:
        evidence = next((
            item for item in node.license_evidence
            if item.observed_version == node.resolved_version
            and item.status in ("NORMALIZED", "UNSUPPORTED") and item.expression_tree
        ), None)
        if evidence is None or any(item.status == "REDACTED" for item in node.license_evidence):
            technical = engine.unknown("LICENSE_EVIDENCE_UNVERIFIED", "Lisans bildirimi, sürümü veya kapsamı doğrulanmadı.", refs)
        elif target.expression_tree is None:
            technical = engine.unknown("TARGET_LICENSE_UNVERIFIED", "Hedef lisans bildirimi doğrulanamadı.", refs)
        else:
            technical = engine.evaluate(
                evidence.expression_tree["root"], target.expression_tree["root"], facts,
                proofs=proofs, evidence_refs=(evidence.source_ref,),
            )
    return DependencyAssessment(node.node_key, technical, evaluate_policy(technical, policy, facts, scope=policy_scope))


def assess_analysis(
    analysis: NpmAnalysis, target_expression: str | None, facts: Facts,
    engine: CompatibilityEngine, policy: PolicyPack, *, policy_scope: str,
    proofs: Mapping[str, tuple[Fulfillment, ...]] | None = None,
) -> tuple[DependencyAssessment, ...]:
    target = normalize_license(target_expression)
    return tuple(
        assess_dependency(node, target, facts, engine, policy, policy_scope=policy_scope,
                          proofs=proofs.get(node.node_key, ()) if proofs else ())
        for node in analysis.inventory.dependencies
    )
