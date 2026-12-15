"""Version-exact, read-only access to validated license clauses."""

from dataclasses import dataclass
from typing import Protocol

KNOWLEDGE_VERSION = "kb-1.0.0"
RAG_KNOWLEDGE_VERSION = "kb-1.1.0"


@dataclass(frozen=True, slots=True)
class SectionKey:
    spdx_id: str
    document_version: str
    section_key: str


@dataclass(frozen=True, slots=True)
class Section:
    section_id: str
    entry_kind: str
    classification: str | None
    official_url: str
    verified_at: str
    integrity_sha256: str
    passage: str
    permissions: tuple[str, ...]
    conditions: tuple[str, ...]
    obligations: tuple[str, ...]
    cross_refs: tuple[tuple[str, str], ...]
    rag_reviewed: bool = False


class KnowledgeError(ValueError):
    pass


class KnowledgeReader(Protocol):
    def read_section(self, knowledge_version: str, key: SectionKey) -> Section: ...
