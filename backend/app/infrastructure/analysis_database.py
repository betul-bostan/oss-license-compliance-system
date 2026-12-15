"""Connections for the local SQLite analysis store."""

from collections.abc import Iterator
from contextlib import closing, contextmanager
from pathlib import Path
import sqlite3
from threading import Lock

from app.infrastructure.sqlite_knowledge import install_knowledge, knowledge_versions

SCHEMA = Path(__file__).with_name("analysis_schema.sql")
PROJECT_ID = "5106d5c1-436d-4b6e-9240-7e5aca047129"


class AnalysisDatabase:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._initialize_lock = Lock()
        self._initialized = False

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path, timeout=5)) as connection:
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys = ON")
            with self._initialize_lock:
                if not self._initialized:
                    self._initialize(connection)
                    self._initialized = True
            yield connection

    @staticmethod
    def _initialize(connection: sqlite3.Connection) -> None:
        # The installer uses a transaction per immutable knowledge version.
        for version in knowledge_versions():
            available = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='license_entries'"
            ).fetchone()
            if not available or not connection.execute(
                "SELECT 1 FROM license_entries WHERE knowledge_version = ? LIMIT 1", (version,)
            ).fetchone():
                try:
                    install_knowledge(connection, version=version)
                except sqlite3.IntegrityError:
                    # Another process can install the same version while this connection waits.
                    if not connection.execute(
                        "SELECT 1 FROM license_entries WHERE knowledge_version = ? LIMIT 1", (version,)
                    ).fetchone():
                        raise
        connection.executescript(SCHEMA.read_text())
        with connection:
            connection.execute("INSERT OR IGNORE INTO projects VALUES (?, ?)", (PROJECT_ID, "Yerel proje"))
