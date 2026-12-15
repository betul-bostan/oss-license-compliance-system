"""Evaluate a versioned institutional policy without changing technical findings."""

from dataclasses import dataclass
from typing import Literal

from app.domain.compatibility import TechnicalResult
from app.domain.decision_models import Condition, Facts, PolicyStatus, TechnicalStatus

Effect = Literal["ALLOW", "DENY", "REVIEW"]
EXAMPLE_SOURCE = "docs/01-domain-research/governance-workflow-concept.md#örnek-kurum-politikası"


@dataclass(frozen=True, slots=True)
class PolicyRule:
    rule_id: str
    scope: str
    outcome: Effect
    rationale: str
    source_ref: str
    condition: Condition | None = None
    technical_statuses: tuple[TechnicalStatus, ...] = ()
    priority: int = 100
    revision: int = 1

    def matches(self, technical: TechnicalResult, facts: Facts) -> bool | None:
        if self.technical_statuses and technical.status not in self.technical_statuses:
            return False
        return self.condition.evaluate(facts) if self.condition else True


@dataclass(frozen=True, slots=True)
class PolicyPack:
    policy_version: str
    rules: tuple[PolicyRule, ...]
    schema_version: str = "0.1"

    def __post_init__(self) -> None:
        if self.schema_version != "0.1" or not self.policy_version:
            raise ValueError("Invalid policy version")
        if len({rule.rule_id for rule in self.rules}) != len(self.rules):
            raise ValueError("Duplicate policy rule")
        if any(not all((rule.rule_id, rule.scope, rule.source_ref, rule.rationale)) or rule.revision < 1
               for rule in self.rules):
            raise ValueError("Policy rule has no auditable basis")


@dataclass(frozen=True, slots=True)
class PolicyDecision:
    status: PolicyStatus
    policy_version: str
    rationale: str
    reason_code: str
    rule_ids: tuple[str, ...]
    policy_sources: tuple[str, ...]
    evidence_refs: tuple[str, ...]
    source_section_ids: tuple[str, ...]


EXAMPLE_SCOPE = "THIRD_PARTY_ADMISSION"
EXAMPLE_POLICY = PolicyPack("POL-EX-001@0.1", (
    PolicyRule("GOV-RULE-001", EXAMPLE_SCOPE, "DENY", "Temsili politika doğrulanmış teknik uyumsuzluğu engelliyor.",
               EXAMPLE_SOURCE, technical_statuses=("INCOMPATIBLE",)),
    PolicyRule("GOV-RULE-003", EXAMPLE_SCOPE, "ALLOW", "Temsili politika doğrulanan teknik yolu ve ifa kayıtlarını kabul ediyor.",
               EXAMPLE_SOURCE, technical_statuses=("COMPATIBLE", "CONDITIONAL")),
))


def evaluate_policy(
    technical: TechnicalResult, pack: PolicyPack, facts: Facts, *, scope: str,
) -> PolicyDecision:
    def decision(status: PolicyStatus, code: str, rationale: str, rules: tuple[PolicyRule, ...] = ()) -> PolicyDecision:
        return PolicyDecision(
            status, pack.policy_version, rationale, code, tuple(rule.rule_id for rule in rules),
            tuple(dict.fromkeys(rule.source_ref for rule in rules)),
            technical.evidence_refs, technical.source_section_ids,
        )

    scoped = tuple(rule for rule in pack.rules if rule.scope == scope)
    checked = [(rule, rule.matches(technical, facts)) for rule in scoped]
    bans = tuple(sorted((rule for rule, state in checked if state is True and rule.outcome == "DENY"),
                        key=lambda rule: (-rule.priority, rule.rule_id)))
    if bans:
        return decision("DENY", "VERIFIED_POLICY_BAN", bans[0].rationale, bans)
    unresolved = tuple(rule for rule, state in checked if state is None and rule.outcome in ("DENY", "REVIEW"))
    if unresolved:
        return decision("REVIEW", "POLICY_CONDITION_UNVERIFIED", "Olası politika kısıtı için kanıt eksik.", unresolved)
    if technical.status not in ("COMPATIBLE", "CONDITIONAL") or not technical.source_section_ids or not technical.evidence_refs:
        return decision("REVIEW", "TECHNICAL_BASIS_UNVERIFIED", "Kapsam veya teknik izin dayanağı doğrulanamadı.")
    if any(duty.trigger_pending or duty.fulfillment_status != "VERIFIED" or not duty.fulfillment_evidence_ref
           for duty in technical.obligations):
        return decision("REVIEW", "FULFILLMENT_UNVERIFIED", "Gerekli koşul veya ifa kanıtı açık.")
    matches = [rule for rule, state in checked if state is True]
    if not matches:
        return decision("REVIEW", "NO_POLICY_ALLOW", "Bu kapsam için uygulanabilir kurum izni bulunamadı.")
    highest = max(rule.priority for rule in matches)
    selected = tuple(sorted((rule for rule in matches if rule.priority == highest), key=lambda rule: rule.rule_id))
    if any(rule.outcome == "REVIEW" for rule in selected):
        return decision("REVIEW", "POLICY_REVIEW_REQUIRED", "Öncelikli politika değerlendirmesi inceleme gerektiriyor.", selected)
    return decision("ALLOW", "VERIFIED_POLICY_ALLOW", selected[0].rationale, selected)
