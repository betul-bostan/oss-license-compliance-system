"""Deterministic evaluation of versioned technical rules on parsed SPDX trees."""

from dataclasses import dataclass
from itertools import product

from app.domain.decision_models import Facts, Fulfillment, Obligation, Rule, RulePack, TechnicalStatus
from app.domain.knowledge import KnowledgeError, KnowledgeReader
from app.domain.spdx_catalog import SPDX_LIST_VERSION
from app.domain.spdx_parser import Node

MAX_PATHS = 64
RANK = {"COMPATIBLE": 0, "CONDITIONAL": 1}


@dataclass(frozen=True, slots=True)
class LicenseTerm:
    identifier: str
    exception: str | None = None
    unresolved: bool = False

    @property
    def label(self) -> str:
        return f"{self.identifier} WITH {self.exception}" if self.exception else self.identifier


Path = tuple[LicenseTerm, ...]


@dataclass(frozen=True, slots=True)
class Alternative:
    source: tuple[str, ...]
    target: tuple[str, ...]
    status: TechnicalStatus
    reason_code: str
    rule_ids: tuple[str, ...] = ()
    source_section_ids: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class TechnicalResult:
    status: TechnicalStatus
    rule_set_version: str
    knowledge_version: str
    rationale: str
    reason_code: str
    rule_ids: tuple[str, ...] = ()
    source_section_ids: tuple[str, ...] = ()
    obligations: tuple[Obligation, ...] = ()
    selected_versions: tuple[str, ...] = ()
    selected_path: int | None = None
    alternatives: tuple[Alternative, ...] = ()
    evidence_refs: tuple[str, ...] = ()
    rule_revisions: tuple[tuple[str, int], ...] = ()
    guidance: tuple[str, ...] = ()


class PathLimit(ValueError):
    pass


def _paths(root: Node, limit: int) -> list[Path]:
    kind = root["kind"]
    if kind == "OR":
        alternatives = []
        for branch in root["children"]:
            alternatives.extend(_paths(branch, limit))
            if len(alternatives) > limit:
                raise PathLimit
        return alternatives
    if kind == "AND":
        combined: list[Path] = [()]
        for branch in root["children"]:
            paths = _paths(branch, limit)
            if len(combined) * len(paths) > limit:
                raise PathLimit
            combined = [left + right for left, right in product(combined, paths)]
        return combined
    if kind == "WITH":
        term, = _paths(root["license"], limit)[0]
        addition = root["addition"]
        if addition["kind"] != "EXCEPTION":
            return [(LicenseTerm(term.identifier, unresolved=True),)]
        return [(LicenseTerm(term.identifier, addition["id"], term.unresolved),)]
    if kind == "LICENSE":
        later = bool(root.get("orLater"))
        return [(LicenseTerm(root["id"] + ("+" if later else ""), unresolved=later),)]
    if kind == "LICENSE_REF":
        prefix = f"DocumentRef-{root['document']}:" if "document" in root else ""
        return [(LicenseTerm(f"{prefix}LicenseRef-{root['reference']}", unresolved=True),)]
    raise ValueError("Unrecognized SPDX AST node")


@dataclass(frozen=True, slots=True)
class _Finding:
    status: TechnicalStatus
    reason: str
    rationale: str
    rule: Rule | None = None
    refs: tuple[str, ...] = ()
    obligations: tuple[Obligation, ...] = ()


def _signature(rule: Rule) -> tuple:
    return rule.outcome, rule.duties, rule.selected_version


class CompatibilityEngine:
    def __init__(self, reader: KnowledgeReader, pack: RulePack, *, max_paths: int = MAX_PATHS) -> None:
        if not 1 <= max_paths <= 1024:
            raise ValueError("Decision path limit must be between 1 and 1024")
        self.reader = reader
        self.pack = pack
        self.max_paths = max_paths
        self._by_direction: dict[tuple[str, str, str | None], list[Rule]] = {}
        for rule in pack.rules:
            key = rule.source, rule.target, rule.source_exception
            self._by_direction.setdefault(key, []).append(rule)

    def unknown(self, code: str, rationale: str, evidence_refs: tuple[str, ...] = ()) -> TechnicalResult:
        return TechnicalResult("UNKNOWN", self.pack.rule_set_version, self.pack.knowledge_version,
                               rationale, code, evidence_refs=evidence_refs)

    def _obligations(
        self, rule: Rule, section_ids: dict, facts: Facts, proofs: tuple[Fulfillment, ...],
    ) -> tuple[Obligation, ...]:
        result = []
        for duty in rule.duties:
            applies = duty.trigger.evaluate(facts) if duty.trigger else True
            if applies is False:
                continue
            section = section_ids[duty.section]
            relevant = [p for p in proofs if (p.action, p.section_id) == (duty.action, section) and p.reference.strip()]
            proven = bool(relevant) and all(p.verified is True for p in relevant)
            disproven = bool(relevant) and all(p.verified is False for p in relevant)
            status = "UNVERIFIED"
            if applies is True and (proven or disproven):
                status = "VERIFIED" if proven else "NOT_FULFILLED"
            reference = min(p.reference for p in relevant) if status != "UNVERIFIED" else None
            result.append(Obligation(duty.action, section, status, reference, applies is None))
        return tuple(result)

    def _pair(self, source: LicenseTerm, target: LicenseTerm, facts: Facts, proofs: tuple[Fulfillment, ...]) -> _Finding:
        verified_proprietary = target.identifier == "LicenseRef-Proprietary" and facts.get("proprietary_target") is True
        if source.unresolved or target.exception or (target.unresolved and not verified_proprietary):
            return _Finding("UNKNOWN", "UNVERIFIED_EXPRESSION_TERM", "Lisans veya ek kapsamı doğrulanamadı.")
        rules = self._by_direction.get((source.identifier, target.identifier, source.exception), ())
        matched = [(rule, rule.condition.evaluate(facts)) for rule in rules]
        known = [rule for rule, state in matched if state is True]
        if not known:
            reason = "CONTEXT_UNVERIFIED" if any(state is None for _, state in matched) else "RULE_NOT_FOUND"
            return _Finding("UNKNOWN", reason, "Bu yönde ve bağlamda doğrulanmış bir kural bulunamadı.")
        priority = max(rule.priority for rule in known)
        champions = [rule for rule in known if rule.priority == priority]
        chosen = min(champions, key=lambda rule: rule.rule_id)
        if any(_signature(rule) != _signature(chosen) for rule in champions):
            return _Finding("UNKNOWN", "RULE_CONFLICT", "Eş öncelikli kurallar farklı sonuç veya yükümlülük üretiyor.")
        if any(state is None and rule.priority >= priority and _signature(rule) != _signature(chosen)
               for rule, state in matched):
            return _Finding("UNKNOWN", "HIGHER_RULE_UNVERIFIED", "Öncelikli kural için gerekli olgu eksik.")
        try:
            section_ids = {
                key: self.reader.read_section(self.pack.knowledge_version, key).section_id
                for key in chosen.source_sections
            }
        except KnowledgeError as error:
            return _Finding("UNKNOWN", f"SOURCE_{error}", "Kuralın gerekli lisans maddesi doğrulanamadı.")
        return _Finding(chosen.outcome, "RULE_APPLIED", chosen.rationale, chosen,
                        tuple(section_ids.values()), self._obligations(chosen, section_ids, facts, proofs))

    @staticmethod
    def _joint(findings: tuple[_Finding, ...], facts: Facts) -> tuple[TechnicalStatus, str]:
        if any(item.status == "INCOMPATIBLE" for item in findings):
            return "INCOMPATIBLE", "REQUIRED_PATH_BLOCKED"
        unknown = next((item for item in findings if item.status == "UNKNOWN"), None)
        if unknown:
            return "UNKNOWN", unknown.reason
        active = {item.action for finding in findings for item in finding.obligations if not item.trigger_pending}
        pending = {item.action for finding in findings for item in finding.obligations if item.trigger_pending}
        for finding in findings:
            if finding.rule:
                for duty in finding.rule.duties:
                    opposites = set(duty.conflicts_with)
                    if duty.action in active and active & opposites:
                        return "INCOMPATIBLE", "OBLIGATION_CONFLICT"
                    if (duty.action in active and pending & opposites) or (duty.action in pending and (active | pending) & opposites):
                        return "UNKNOWN", "OBLIGATION_CONFLICT_UNVERIFIED"
        if len(findings) > 1 and facts.get("joint_terms_verified") is not True:
            return "UNKNOWN", "JOINT_TERMS_UNVERIFIED"
        if any(item.status == "CONDITIONAL" for item in findings):
            return "CONDITIONAL", "VERIFIED_CONDITIONAL_PATH"
        return "COMPATIBLE", "VERIFIED_COMPATIBLE_PATH"

    def evaluate(
        self, source: Node, target: Node, facts: Facts, *,
        proofs: tuple[Fulfillment, ...] = (), evidence_refs: tuple[str, ...] = (),
    ) -> TechnicalResult:
        if self.pack.spdx_list_version != SPDX_LIST_VERSION:
            return self.unknown("SPDX_VERSION_MISMATCH", "Kural ve ifade sözlüğü sürümleri uyuşmuyor.", evidence_refs)
        try:
            sources, targets = _paths(source, self.max_paths), _paths(target, self.max_paths)
        except PathLimit:
            return self.unknown("PATH_LIMIT", "Alternatif yol sınırı aşıldı.", evidence_refs)
        comparison_count = sum(map(len, sources)) * sum(map(len, targets))
        if len(sources) * len(targets) > self.max_paths or comparison_count > self.max_paths**2:
            return self.unknown("PATH_LIMIT", "Alternatif yol sınırı aşıldı.", evidence_refs)
        alternatives = []
        candidate_findings = []
        for src, dst in product(sources, targets):
            findings = tuple(self._pair(left, right, facts, proofs) for left, right in product(src, dst))
            status, reason = self._joint(findings, facts)
            alternatives.append(Alternative(
                tuple(t.label for t in src), tuple(t.label for t in dst), status, reason,
                tuple(dict.fromkeys(item.rule.rule_id for item in findings if item.rule)),
                tuple(dict.fromkeys(ref for item in findings for ref in item.refs)),
            ))
            candidate_findings.append(findings)
        viable = [i for i, entry in enumerate(alternatives) if entry.status in RANK]
        if viable:
            selected = min(viable, key=lambda i: (RANK[alternatives[i].status], i))
        else:
            selected = next((i for i, entry in enumerate(alternatives) if entry.status == "UNKNOWN"), 0)
        outcome = alternatives[selected]
        findings = candidate_findings[selected]
        make_choice = outcome.status in RANK
        rationale = " ".join(dict.fromkeys(item.rationale for item in findings))
        if len(alternatives) > 1:
            if make_choice:
                rationale += " Teknik durum önceliği ve özgün SPDX dal sırasıyla yol seçildi."
            else:
                rationale += " Doğrulanmış uygulanabilir alternatif yol yok."
        return TechnicalResult(
            outcome.status, self.pack.rule_set_version, self.pack.knowledge_version,
            rationale, outcome.reason_code,
            tuple(dict.fromkeys(item.rule.rule_id for item in findings if item.rule)),
            tuple(dict.fromkeys(ref for item in findings for ref in item.refs)),
            tuple(dict.fromkeys(duty for item in findings for duty in item.obligations)),
            tuple(dict.fromkeys(item.rule.selected_version for item in findings if item.rule and item.rule.selected_version)),
            selected if make_choice else None, tuple(alternatives), evidence_refs,
            tuple(dict.fromkeys((item.rule.rule_id, item.rule.revision) for item in findings if item.rule)),
            tuple(dict.fromkeys(url for item in findings if item.rule for url in item.rule.guidance)),
        )
