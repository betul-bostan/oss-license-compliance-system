"""Install the bundled knowledge snapshot and serve read-only exact lookups."""

from collections.abc import Iterator
from contextlib import closing, contextmanager
from datetime import datetime
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from urllib.parse import urlsplit
from uuid import NAMESPACE_URL, uuid5

from app.domain.knowledge import KNOWLEDGE_VERSION, RAG_KNOWLEDGE_VERSION, KnowledgeError, Section, SectionKey
from app.domain.spdx_catalog import PLANNED_KNOWLEDGE_IDS, load_catalog

SEED = Path(__file__).with_name("knowledge_data") / "seed.json"
SEED_SHA256 = "72a3b4e9cceb46b9aada0907ed58045d495767fa14abb73c54c91482838bedfb"
RAG_SEED_SHA256 = "a7601d5b05daba65d6bc8fb3574f1c709b7f6951ef5e2e2d5fabcdfec1bce001"
RELATION_KINDS = {"REQUIRES_SECTION", "EXCEPTION_TEXT", "INCORPORATES_SECTION", "SECONDARY_LICENSE_CONDITION"}

ENTRY_DDL = """
CREATE TABLE IF NOT EXISTS license_entries (
    id TEXT PRIMARY KEY NOT NULL,
    knowledge_version TEXT NOT NULL,
    spdx_id TEXT NOT NULL,
    document_version TEXT NOT NULL,
    entry_kind TEXT NOT NULL CHECK(entry_kind IN ('LICENSE', 'EXCEPTION')),
    classification TEXT,
    UNIQUE(knowledge_version, spdx_id, document_version)
)
"""
SECTION_DDL = """
CREATE TABLE IF NOT EXISTS license_sections (
    id TEXT PRIMARY KEY NOT NULL,
    license_entry_id TEXT NOT NULL REFERENCES license_entries(id),
    section_key TEXT NOT NULL,
    official_url TEXT NOT NULL,
    verified_at TEXT NOT NULL,
    integrity_sha256 TEXT NOT NULL CHECK(length(integrity_sha256) = 64),
    passage TEXT NOT NULL CHECK(length(trim(passage)) > 0),
    permissions TEXT NOT NULL,
    conditions TEXT NOT NULL,
    obligations TEXT NOT NULL,
    cross_refs TEXT NOT NULL,
    UNIQUE(license_entry_id, section_key)
)
"""
QUERY = """
SELECT license_sections.*, entry_kind, classification, knowledge_version, spdx_id, document_version FROM license_sections
JOIN license_entries ON license_entries.id = license_sections.license_entry_id
WHERE knowledge_version = ?
"""


def _stable_id(*parts: str) -> str:
    return str(uuid5(NAMESPACE_URL, "oss-license-compliance/knowledge/" + "/".join(parts)))


def _digest(value: str) -> str:
    return sha256(value.encode()).hexdigest()


@cache
def _verified_seed(version: str = KNOWLEDGE_VERSION) -> dict:
    if version not in knowledge_versions():
        raise KnowledgeError("KNOWLEDGE_VERSION_MISMATCH")
    path, digest = (SEED, SEED_SHA256) if version == KNOWLEDGE_VERSION else (SEED.with_name("seed-rag.json"), RAG_SEED_SHA256)
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise KnowledgeError("INTEGRITY_MISMATCH")
    document = json.loads(raw)
    if document["knowledge_version"] != version:
        raise KnowledgeError("KNOWLEDGE_VERSION_MISMATCH")
    return document


@cache
def _section_pins(version: str) -> dict:
    seed = _verified_seed(version)
    versions = {entry["spdx_id"]: entry["document_version"] for entry in seed["entries"]}
    return {
        _stable_id(version, entry["spdx_id"], entry["document_version"], clause["section_key"]):
            (entry["official_url"], seed["verified_at"], clause["integrity_sha256"],
             entry["entry_kind"], entry["classification"], clause,
             [[kind, _stable_id(version, spdx_id, versions[spdx_id], key)]
              for kind, spdx_id, key in clause["cross_refs"]])
        for entry in seed["entries"] for clause in entry["sections"]
    }


def knowledge_versions() -> tuple[str, ...]:
    return (KNOWLEDGE_VERSION, RAG_KNOWLEDGE_VERSION)


def install_knowledge(connection: sqlite3.Connection, *, version: str = KNOWLEDGE_VERSION) -> None:
    """Install one immutable version. Existing entries are never overwritten."""
    if version not in knowledge_versions():
        raise KnowledgeError("KNOWLEDGE_VERSION_MISMATCH")
    document = _verified_seed(version)

    records = document["entries"]
    included = {item["spdx_id"] for item in records if item["entry_kind"] == "LICENSE"}
    if included != PLANNED_KNOWLEDGE_IDS:
        raise KnowledgeError("KNOWLEDGE_SCOPE_MISMATCH")

    catalog = load_catalog()
    sections = {
        (entry["spdx_id"], clause["section_key"]): _stable_id(
            version, entry["spdx_id"], entry["document_version"], clause["section_key"]
        )
        for entry in records for clause in entry["sections"]
    }

    if connection.in_transaction:
        raise KnowledgeError("TRANSACTION_ALREADY_OPEN")
    connection.execute("PRAGMA foreign_keys = ON")
    with connection:
        connection.execute("BEGIN")
        connection.execute(ENTRY_DDL)
        connection.execute(SECTION_DDL)
        for entry in records:
            spdx_id = entry["spdx_id"]
            kind = entry["entry_kind"]
            identifiers = catalog.licenses if kind == "LICENSE" else catalog.exceptions
            if spdx_id.lower() not in identifiers or not entry["sections"]:
                raise KnowledgeError("UNVERIFIED_IDENTIFIER")
            document_version = entry["document_version"]
            entry_id = _stable_id(version, spdx_id, document_version)
            connection.execute(
                "INSERT INTO license_entries VALUES (?, ?, ?, ?, ?, ?)",
                (entry_id, version, spdx_id, document_version, kind, entry["classification"]),
            )
            for clause in entry["sections"]:
                key = clause["section_key"]
                cross_refs = []
                for relation, related_id, related_key in clause["cross_refs"]:
                    target = sections.get((related_id, related_key))
                    if relation not in RELATION_KINDS or target is None:
                        raise KnowledgeError("REFERENCE_UNRESOLVED")
                    cross_refs.append((relation, target))
                connection.execute(
                    "INSERT INTO license_sections VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (sections[spdx_id, key], entry_id, key, entry["official_url"],
                     document["verified_at"], clause["integrity_sha256"], clause["passage"],
                     json.dumps(clause["permissions"]), json.dumps(clause["conditions"]),
                     json.dumps(clause["obligations"]), json.dumps(cross_refs)),
                )
        reader = SqliteKnowledgeReader(connection)
        for entry in records:
            for clause in entry["sections"]:
                reader.read_section(version, SectionKey(
                    entry["spdx_id"], entry["document_version"], clause["section_key"],
                ))


class SqliteKnowledgeReader:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def _row(self, suffix: str, params: tuple[str, ...]) -> sqlite3.Row:
        cursor = self._connection.cursor()
        cursor.row_factory = sqlite3.Row
        row = cursor.execute(QUERY + suffix, params).fetchone()
        if row is None:
            raise KnowledgeError("MISSING")
        return row

    @staticmethod
    def _section(row: sqlite3.Row) -> Section:
        if _stable_id(row["knowledge_version"], row["spdx_id"], row["document_version"], row["section_key"]) != row["id"]:
            raise KnowledgeError("UNVERIFIED_SECTION")
        pin = _section_pins(row["knowledge_version"]).get(row["id"])
        if pin is None:
            raise KnowledgeError("UNVERIFIED_SECTION")
        if (row["official_url"], row["verified_at"], row["integrity_sha256"],
                row["entry_kind"], row["classification"]) != pin[:5]:
            raise KnowledgeError("UNVERIFIED_SECTION")
        passage = row["passage"]
        if not isinstance(passage, str) or not passage.strip() or _digest(passage) != row["integrity_sha256"]:
            raise KnowledgeError("INTEGRITY_MISMATCH")
        try:
            date = datetime.fromisoformat(row["verified_at"])
            url = urlsplit(row["official_url"])
            if date.tzinfo is None or url.scheme != "https" or not url.hostname or url.username or url.password:
                raise ValueError
            attributes = [json.loads(row[field]) for field in ("permissions", "conditions", "obligations")]
            if any(not isinstance(items, list) or not all(isinstance(x, str) and x for x in items) for items in attributes):
                raise ValueError
            refs = json.loads(row["cross_refs"])
            if not isinstance(refs, list) or any(
                not isinstance(ref, list) or len(ref) != 2
                or not isinstance(ref[0], str) or ref[0] not in RELATION_KINDS
                or not isinstance(ref[1], str) or not ref[1]
                for ref in refs
            ):
                raise ValueError
        except (ValueError, TypeError) as error:
            raise KnowledgeError("UNVERIFIED_SECTION") from error
        if refs != pin[6]:
            raise KnowledgeError("REFERENCE_UNRESOLVED")
        clause = pin[5]
        if attributes != [clause[name] for name in ("permissions", "conditions", "obligations")]:
            raise KnowledgeError("UNVERIFIED_SECTION")
        return Section(row["id"], row["entry_kind"], row["classification"], row["official_url"],
                       row["verified_at"], row["integrity_sha256"], passage,
                       *(tuple(items) for items in attributes), tuple(tuple(ref) for ref in refs), clause.get("rag_reviewed", False))

    def read_section(self, knowledge_version: str, key: SectionKey) -> Section:
        root = self._section(self._row(
            " AND spdx_id = ? AND document_version = ? AND section_key = ?",
            (knowledge_version, key.spdx_id, key.document_version, key.section_key),
        ))
        self._validate_links(knowledge_version, root, set(), set())
        return root

    def read_section_id(self, knowledge_version: str, section_id: str) -> tuple[SectionKey, Section]:
        row = self._row(" AND license_sections.id = ?", (knowledge_version, section_id))
        key = SectionKey(row["spdx_id"], row["document_version"], row["section_key"])
        return key, self.read_section(knowledge_version, key)

    def _validate_links(self, version: str, section: Section, active: set[str], checked: set[str]) -> None:
        if section.section_id in active:
            raise KnowledgeError("REFERENCE_UNRESOLVED")
        if section.section_id in checked:
            return
        active.add(section.section_id)
        for _, target in section.cross_refs:
            try:
                child = self._section(self._row(" AND license_sections.id = ?", (version, target)))
                self._validate_links(version, child, active, checked)
            except KnowledgeError as error:
                raise KnowledgeError("REFERENCE_UNRESOLVED") from error
        active.remove(section.section_id)
        checked.add(section.section_id)


@contextmanager
def open_bundled_knowledge() -> Iterator[SqliteKnowledgeReader]:
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        connection.execute("PRAGMA query_only = ON")
        yield SqliteKnowledgeReader(connection)
