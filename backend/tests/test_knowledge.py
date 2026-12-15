from contextlib import closing
from hashlib import sha256
import json
import sqlite3

import pytest

from app.domain.knowledge import KNOWLEDGE_VERSION, KnowledgeError, SectionKey
from app.domain.spdx_catalog import PLANNED_KNOWLEDGE_IDS
from app.infrastructure.sqlite_knowledge import SEED, SqliteKnowledgeReader, install_knowledge

MIT_NOTICE = SectionKey("MIT", "unversioned-v3.29.0", "permission-notice")


def test_pinned_sources_resolve_after_reopening_persistent_database(tmp_path) -> None:
    path = tmp_path / "knowledge.sqlite3"
    with closing(sqlite3.connect(path)) as writer:
        install_knowledge(writer)
        ids = writer.execute("SELECT spdx_id FROM license_entries WHERE entry_kind = 'LICENSE'").fetchall()
        assert {row[0] for row in ids} == PLANNED_KNOWLEDGE_IDS
        assert writer.execute("PRAGMA foreign_key_check").fetchall() == []
        assert writer.execute("SELECT count(*) FROM license_sections").fetchone() == (50,)
    with closing(sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)) as reader:
        knowledge = SqliteKnowledgeReader(reader)
        mit = knowledge.read_section(KNOWLEDGE_VERSION, MIT_NOTICE)
        assert mit.permissions and mit.conditions and mit.obligations
        assert sha256(mit.passage.encode()).hexdigest() == mit.integrity_sha256
        assert mit.official_url == "https://opensource.org/license/mit"
        mpl = knowledge.read_section(KNOWLEDGE_VERSION, SectionKey("MPL-2.0", "2.0", "3.3"))
        assert len(mpl.cross_refs) == 2
        linux = knowledge.read_section(KNOWLEDGE_VERSION, SectionKey("Linux-syscall-note", "unversioned-v3.29.0", "note"))
        assert linux.entry_kind == "EXCEPTION"
        assert linux.classification is None


@pytest.mark.parametrize(
    ("version", "key"),
    [
        ("kb-other", MIT_NOTICE),
        (KNOWLEDGE_VERSION, SectionKey("MIT", "missing", "permission-notice")),
        (KNOWLEDGE_VERSION, SectionKey("mit", "unversioned-v3.29.0", "permission-notice")),
        (KNOWLEDGE_VERSION, SectionKey("MIT", "unversioned-v3.29.0", "missing")),
    ],
)
def test_missing_knowledge_never_falls_back(version: str, key: SectionKey) -> None:
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        with pytest.raises(KnowledgeError, match="MISSING"):
            SqliteKnowledgeReader(connection).read_section(version, key)


@pytest.mark.parametrize(
    ("column", "value", "code"),
    [
        ("passage", "changed", "INTEGRITY_MISMATCH"),
        ("official_url", "https://unverified.invalid/", "UNVERIFIED_SECTION"),
        ("permissions", '["invented permission"]', "UNVERIFIED_SECTION"),
    ],
)
def test_corrupt_or_unverified_clause_is_rejected(column: str, value: str, code: str) -> None:
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        connection.execute(f"UPDATE license_sections SET {column} = ? WHERE section_key = ?", (value, MIT_NOTICE.section_key))
        with pytest.raises(KnowledgeError, match=code):
            SqliteKnowledgeReader(connection).read_section(KNOWLEDGE_VERSION, MIT_NOTICE)


def test_missing_or_suppressed_cross_reference_is_rejected() -> None:
    key = SectionKey("MPL-2.0", "2.0", "3.3")
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        connection.execute("DELETE FROM license_sections WHERE section_key = 'exhibit-b'")
        with pytest.raises(KnowledgeError, match="REFERENCE_UNRESOLVED"):
            SqliteKnowledgeReader(connection).read_section(KNOWLEDGE_VERSION, key)
        connection.execute("UPDATE license_sections SET cross_refs = '[]' WHERE section_key = '3.3'")
        with pytest.raises(KnowledgeError, match="REFERENCE_UNRESOLVED"):
            SqliteKnowledgeReader(connection).read_section(KNOWLEDGE_VERSION, key)


def test_reinstall_never_overwrites_a_published_snapshot() -> None:
    with closing(sqlite3.connect(":memory:")) as connection:
        install_knowledge(connection)
        with pytest.raises(sqlite3.IntegrityError):
            install_knowledge(connection)
        assert connection.execute("SELECT count(*) FROM license_sections").fetchone() == (50,)
        assert SqliteKnowledgeReader(connection).read_section(KNOWLEDGE_VERSION, MIT_NOTICE).passage


def test_source_history_records_immutable_commit_and_upstream_digest() -> None:
    seed = json.loads(SEED.read_bytes())
    for entry in seed["entries"]:
        assert seed["snapshot_commit"] in entry["snapshot_url"]
        assert len(bytes.fromhex(entry["snapshot_sha256"])) == 32
        assert entry["source_id"].startswith("SRC-")
