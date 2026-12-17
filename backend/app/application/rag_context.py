"""Retrieve exact, reviewed clauses from the version pinned on the analysis."""

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from hashlib import sha256
import json
from typing import Protocol
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from app.application.llm_port import PROMPT_VERSION, INSTRUCTIONS, OUTPUT_SCHEMA, ExplanationRequest
from app.domain.knowledge import KnowledgeError, Section, SectionKey
from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import InputError, read_json_object
from app.domain.spdx_normalization import SENSITIVE

MAX_CANDIDATE_BYTES = 128 * 1024
TECHNICAL_STATES = ("COMPATIBLE", "CONDITIONAL", "INCOMPATIBLE", "UNKNOWN")


class RagReader(Protocol):
    def read_section(self, knowledge_version: str, key: SectionKey) -> Section: ...
    def read_section_id(self, knowledge_version: str, section_id: str) -> tuple[SectionKey, Section]: ...


class ExplanationGate(ValueError):
    pass


@dataclass(frozen=True, slots=True)
class Passage:
    key: SectionKey
    section: Section


def retrieve_passages(reader: RagReader, version: str, ids: Iterable[str]) -> tuple[Passage, ...]:
    found: dict[str, Passage] = {}
    active: set[str] = set()

    def visit(section_id: str) -> None:
        if section_id in active:
            raise ExplanationGate("REFERENCE_UNRESOLVED")
        if section_id in found:
            return
        if len(found) >= 64:
            raise ExplanationGate("CONTEXT_LIMIT")
        active.add(section_id)
        try:
            key, candidate = reader.read_section_id(version, section_id)
            section = reader.read_section(version, key)
        except KnowledgeError as error:
            raise ExplanationGate("SOURCE_INTEGRITY_FAILURE" if "INTEGRITY" in str(error) else "SOURCE_UNAVAILABLE") from error
        if (candidate != section or section.section_id != section_id
                or sha256(section.passage.encode()).hexdigest() != section.integrity_sha256):
            raise ExplanationGate("SOURCE_INTEGRITY_FAILURE")
        if not section.rag_reviewed or not section.passage.strip() or SENSITIVE.search(section.passage):
            raise ExplanationGate("INSUFFICIENT_SOURCE_PASSAGE")
        found[section_id] = Passage(key, section)
        for _kind, target in section.cross_refs:
            visit(target)
        active.remove(section_id)

    for section_id in ids:
        visit(section_id)
    if not found:
        raise ExplanationGate("SOURCE_UNAVAILABLE")
    return tuple(found.values())


DutyFacts = tuple[tuple[str, str, str], ...]
ACTIONS = {
    "KEEP_MIT_NOTICE": "MIT telif ve izin bildirimlerini koruma",
    "KEEP_APACHE_TERMS": "Apache lisans metnini ve gerekli bildirimleri sağlama",
    "KEEP_APACHE_NOTICE": "varsa ilgili NOTICE atıflarını koruma",
    "KEEP_GPL_TERMS": "birleşik çalışmada GPL koşullarını koruma",
    "KEEP_GPL_NOTICES": "GPL bildirimlerini koruma",
    "PROVIDE_GPL_SOURCE": "nesne kodu dağıtımında karşılık gelen kaynak kodunu sağlama",
    "KEEP_LGPL_NOTICES": "LGPL bildirimlerini koruma",
    "PROVIDE_RELINK_MATERIAL": "yeniden bağlama için gereken malzemeleri sağlama",
    "PRESERVE_REPLACEABLE_LIBRARY": "kütüphanenin değiştirilebilirliğini koruma",
    "PROVIDE_INSTALLATION_INFORMATION": "gerektiğinde kurulum bilgilerini sağlama",
    "KEEP_MPL_SOURCE": "kapsanan kaynak dosyalarında MPL koşullarını koruma",
    "PROVIDE_MPL_SOURCE_ACCESS": "MPL kapsamındaki kaynak koduna erişim sağlama",
    "PRESERVE_MPL_RECIPIENT_CHOICE": "alıcının lisans seçimini koruma",
    "OFFER_AGPL_NETWORK_SOURCE": "ağ üzerinden etkileşenlere kaynak kodunu sunma",
}
FULFILLMENT = {"UNVERIFIED": "ifa doğrulanmadı", "VERIFIED": "ifa doğrulandı",
               "NOT_FULFILLED": "ifa eksik"}


def claim_choices(passages: tuple[Passage, ...], duties: DutyFacts) -> dict[str, list[str]]:
    sections = {part.section.section_id: part for part in passages}
    notes = {key: [] for key in sections}
    for key, action, state in dict.fromkeys(duties):
        if (key not in sections or action not in sections[key].section.obligations
                or action not in ACTIONS or state not in FULFILLMENT):
            raise ExplanationGate("UNSUPPORTED_CLAIM")
        notes[key].append(f"{ACTIONS[action]} koşulu için {FULFILLMENT[state]}.")
    choices = {}
    for key, part in sections.items():
        label = f"{part.key.spdx_id} ({part.key.section_key})"
        detail = " ".join(notes[key])
        if not detail:
            detail = "kapsam ve koşullar değerlendirmeye alındı."
        choices[key] = [f"{label} için {detail}", f"{label} kapsamında {detail}"]
    return choices


def decision_summary(technical: Mapping[str, int], policies: Mapping[str, int]) -> str:
    labels = {"CONDITIONAL": "koşullu", "COMPATIBLE": "uyumlu", "INCOMPATIBLE": "uyumsuz", "UNKNOWN": "belirsiz",
              "ALLOW": "izin", "DENY": "ret", "REVIEW": "inceleme"}
    def describe(counts: Mapping[str, int]) -> str:
        return ", ".join(f"{counts[key]} {label} ({key})" for key, label in labels.items() if counts.get(key))
    parts = [f"Teknik değerlendirmede {describe(technical)} sonucu kaydedildi.",
             f"Kurum politikası {describe(policies)} kararı verdi."]
    if technical.get("CONDITIONAL"):
        parts.append("Geçerli koşullar karşılanmadan uyumluluk kesinleşmez.")
    if technical.get("INCOMPATIBLE"):
        parts.append("İncelenen kullanımda lisans koşulları birlikte karşılanamıyor.")
    if policies.get("REVIEW"):
        parts.append("İnceleme gereken kayıtlar için koşulları ve yerine getirme kanıtlarını kontrol edin.")
    if policies.get("DENY"):
        parts.append("Kurumun engellediği kayıtlar için rapordaki politika gerekçesini inceleyin.")
    if technical.get("UNKNOWN"):
        parts.append("Belirsiz kayıtlarda kesin bir lisans sonucu çıkarılamadı.")
    return " ".join(parts)


def prepare_request(passages: tuple[Passage, ...], duties: DutyFacts, counts: Mapping[str, int], *,
                    context_limit: int, output_tokens: int) -> tuple[ExplanationRequest, int]:
    if len(passages) > 16:
        raise ExplanationGate("CONTEXT_LIMIT")
    choices = claim_choices(passages, duties)
    context = {
        "promptVersion": PROMPT_VERSION,
        "technicalCounts": {status: counts.get(status, 0) for status in TECHNICAL_STATES},
        "sources": [
            {"sectionId": part.section.section_id, "spdxId": part.key.spdx_id,
             "documentVersion": part.key.document_version, "sectionKey": part.key.section_key,
             "passage": part.section.passage, "choices": choices[part.section.section_id]} for part in passages
        ],
    }
    # UTF-8 bytes are a conservative bound for the text tokens, with room for the protocol envelope.
    schema = json.dumps(OUTPUT_SCHEMA, separators=(",", ":"))
    overhead = len(INSTRUCTIONS.encode()) + len(schema.encode()) + 1024
    for variants in (2, 1):
        # Remove only redundant wording. Never split a clause or drop a cross-reference.
        for source in context["sources"]:
            source["choices"] = source["choices"][:variants]
        data = json.dumps(context, ensure_ascii=False, separators=(",", ":"))
        upper = len(data.encode()) + overhead
        if upper + output_tokens <= context_limit:
            return ExplanationRequest(data, output_tokens), upper
    raise ExplanationGate("CONTEXT_LIMIT")


class Claim(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", str_strip_whitespace=True)
    text: str = Field(min_length=1)
    sectionIds: list[str] = Field(min_length=1, max_length=16)


class Candidate(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", str_strip_whitespace=True)
    text: str = Field(min_length=1)
    claims: list[Claim] = Field(min_length=1, max_length=16)


def validated_explanation(candidate: str, passages: tuple[Passage, ...], duties: DutyFacts,
                          technical: Mapping[str, int], policies: Mapping[str, int]) -> tuple[dict, tuple[tuple[int, str], ...]]:
    try:
        raw = read_json_object(candidate.encode(), InputLimits(max_bytes=MAX_CANDIDATE_BYTES, max_depth=8))
        body = Candidate.model_validate(raw)
    except (InputError, UnicodeError, ValidationError) as error:
        raise ExplanationGate("INVALID_OUTPUT_SCHEMA") from error

    allowed = {item.section.section_id: item for item in passages}
    choices = claim_choices(passages, duties)
    validated = []
    rows = []
    seen = set()
    for index, claim in enumerate(body.claims):
        for key in claim.sectionIds:
            try:
                if str(UUID(key)) != key or key not in allowed:
                    raise ValueError
            except ValueError as error:
                raise ExplanationGate("INVALID_CITATION") from error
        if len(claim.sectionIds) != 1 or claim.sectionIds[0] in seen:
            raise ExplanationGate("UNSUPPORTED_CLAIM")
        key = claim.sectionIds[0]
        part = allowed[key]
        seen.add(key)
        if claim.text in choices[key]:
            text = claim.text
        elif claim.text == part.section.passage.strip():
            # Map verified verbatim responses from the original port to the same Turkish rendering.
            text = choices[key][0]
        else:
            raise ExplanationGate("UNSUPPORTED_CLAIM")
        citation = {
            "sectionId": key, "spdxId": part.key.spdx_id, "documentVersion": part.key.document_version,
            "sectionKey": part.key.section_key, "officialUrl": part.section.official_url,
        }
        validated.append({"text": text, "citations": [citation]})
        rows.append((index, key))
    if seen != allowed.keys():
        raise ExplanationGate("UNSUPPORTED_CLAIM")
    if body.text != "\n".join(claim.text for claim in body.claims):
        raise ExplanationGate("DECISION_MISMATCH")
    return {"text": decision_summary(technical, policies), "claims": validated}, tuple(rows)
