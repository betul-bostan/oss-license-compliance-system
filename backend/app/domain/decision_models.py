from collections.abc import Mapping
from dataclasses import dataclass
from typing import Literal

from app.domain.knowledge import SectionKey
from app.domain.spdx_catalog import load_catalog

TechnicalStatus = Literal["COMPATIBLE", "CONDITIONAL", "INCOMPATIBLE", "UNKNOWN"]
PolicyStatus = Literal["ALLOW", "DENY", "REVIEW"]
Fact = bool | str | tuple[str, ...]
Facts = Mapping[str, Fact]
FulfillmentStatus = Literal["VERIFIED", "UNVERIFIED", "NOT_FULFILLED"]

BOOLEAN_FACTS = frozenset({
    "modified", "separate_permission", "contribution_authorized", "apache_notice", "all_v3_eligible",
    "package_scope_verified", "proprietary_target", "library_scope_verified", "relink_path_available",
    "other_relink_path_excluded", "installation_info_required", "reverse_engineering_allowed",
    "separate_files_verified", "mpl_larger_work", "mpl_exhibit_b", "mpl_legacy_only",
    "network_interaction", "joint_terms_verified", "syscall_scope_verified",
})
ENUM_FACTS = {
    "integration": frozenset({"COMBINED", "INDEPENDENT"}),
    "distribution_form": frozenset({"SOURCE", "BINARY"}),
    "relink_route": frozenset({"STATIC_MATERIAL", "SHARED_LIBRARY"}),
}
DISTRIBUTION = frozenset({"DISTRIBUTED", "NETWORK_ACCESS", "INTERNAL"})


@dataclass(frozen=True, slots=True)
class Check:
    field: str
    value: bool | str
    operator: Literal["EQ", "CONTAINS"] = "EQ"

    def __post_init__(self) -> None:
        if self.field in BOOLEAN_FACTS and self.operator == "EQ" and type(self.value) is bool:
            return
        if self.field in ENUM_FACTS and self.operator == "EQ" and self.value in ENUM_FACTS[self.field]:
            return
        if self.field == "distribution" and self.operator == "CONTAINS" and self.value in DISTRIBUTION:
            return
        raise ValueError(f"Invalid predicate field or value: {self.field}")

    def evaluate(self, facts: Facts) -> bool | None:
        actual = facts.get(self.field)
        if self.field in BOOLEAN_FACTS:
            return actual == self.value if type(actual) is bool else None
        if self.field in ENUM_FACTS:
            return actual == self.value if isinstance(actual, str) and actual in ENUM_FACTS[self.field] else None
        if (
            not isinstance(actual, tuple) or not actual or not all(isinstance(x, str) and x in DISTRIBUTION for x in actual)
            or len(set(actual)) != len(actual) or ("INTERNAL" in actual and len(actual) != 1)
        ):
            return None
        return self.value in actual


@dataclass(frozen=True, slots=True)
class Condition:
    operator: Literal["ALL", "ANY", "NOT"]
    terms: tuple["Condition | Check", ...]

    def __post_init__(self) -> None:
        if not self.terms or (self.operator == "NOT" and len(self.terms) != 1):
            raise ValueError("Invalid condition arity")

    def evaluate(self, facts: Facts) -> bool | None:
        answers = tuple(term.evaluate(facts) for term in self.terms)
        if self.operator == "NOT":
            return None if answers[0] is None else not answers[0]
        if self.operator == "ALL":
            return False if False in answers else None if None in answers else True
        return True if True in answers else None if None in answers else False


@dataclass(frozen=True, slots=True)
class Duty:
    action: str
    section: SectionKey
    trigger: Check | None = None
    conflicts_with: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Fulfillment:
    action: str
    section_id: str
    reference: str
    verified: bool


@dataclass(frozen=True, slots=True)
class Obligation:
    action: str
    section_id: str
    fulfillment_status: FulfillmentStatus
    fulfillment_evidence_ref: str | None
    trigger_pending: bool = False


@dataclass(frozen=True, slots=True)
class Rule:
    rule_id: str
    source: str
    target: str
    condition: Condition
    outcome: TechnicalStatus
    rationale: str
    source_sections: tuple[SectionKey, ...]
    duties: tuple[Duty, ...] = ()
    priority: int = 100
    revision: int = 1
    source_exception: str | None = None
    selected_version: str | None = None
    guidance: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class RulePack:
    rule_set_version: str
    knowledge_version: str
    spdx_list_version: str
    rules: tuple[Rule, ...]
    schema_version: str = "0.1"

    def __post_init__(self) -> None:
        if self.schema_version != "0.1" or not all((self.rule_set_version, self.knowledge_version, self.spdx_list_version)):
            raise ValueError("Invalid rule package version")
        catalog = load_catalog()
        ids = set()
        scopes: dict[tuple, Rule] = {}
        for rule in self.rules:
            if not rule.rule_id or rule.rule_id in ids or rule.revision < 1 or not rule.source_sections:
                raise ValueError("Invalid or duplicate technical rule")
            if (
                rule.source.lower() not in catalog.licenses
                or (rule.target != "LicenseRef-Proprietary" and rule.target.lower() not in catalog.licenses)
                or (rule.source_exception is not None and rule.source_exception.lower() not in catalog.exceptions)
            ):
                raise ValueError("Unrecognized identifier in technical rule")
            if any(duty.section not in rule.source_sections for duty in rule.duties):
                raise ValueError("Unreferenced obligation section")
            key = (rule.source, rule.target, rule.source_exception, rule.priority, rule.condition)
            previous = scopes.get(key)
            if previous and (previous.outcome, previous.duties, previous.selected_version) != (
                rule.outcome, rule.duties, rule.selected_version,
            ):
                raise ValueError("Conflicting rules for the same predicate")
            scopes[key] = rule
            ids.add(rule.rule_id)
