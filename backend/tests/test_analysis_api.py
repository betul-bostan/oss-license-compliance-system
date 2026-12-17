import asyncio
from contextlib import closing
import json
import sqlite3

import httpx
import pytest

from app.domain.technical_rules import RULES
from app.main import create_app

BASE = "/api/v1/analyses"


def request(path, method="GET", app=None, **kwargs):
    async def run():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test.invalid") as client:
            return await client.request(method, path, **kwargs)
    return asyncio.run(run())


def upload(app, manifest=None, lock=None, options=None):
    files = {}
    if manifest is not None:
        files["manifest"] = ("package.json", json.dumps(manifest))
    if lock is not None:
        files["lockfile"] = ("package-lock.json", json.dumps(lock))
    if options is not None:
        files["options"] = (None, json.dumps(options))
    return request(BASE, "POST", app, files=files)


LOCK = {"lockfileVersion":3,"packages":{
    "":{"dependencies":{"a":"1.0.0","b":"1.0.0"}},
    "node_modules/a":{"version":"1.0.0","license":"MIT","dependencies":{"missing":"1.0.0"}},
    "node_modules/b":{"version":"1.0.0","license":"Apache-2.0"},
}}


def test_create_and_reopen_persistent_report_with_separate_decisions(tmp_path):
    path = tmp_path / "db.sqlite"
    app = create_app(path)
    assert request(BASE, app=app).json() == {"items": [], "nextCursor": None}
    created = upload(app, lock=LOCK, options={"usageContext":{
        "targetLicenseExpression":"GPL-2.0-only","integration":"COMBINED","distribution":["DISTRIBUTED"],
    }})
    assert created.status_code == 201, created.text
    url = created.headers["Location"]
    old = create_app(path)
    report = request(url+"/report", app=old).json()
    assert report["analysis"] == created.json()
    assert report["analysis"]["completeness"] == "PARTIAL"
    assert len(report["dependencies"]) == len(report["policyDecisions"]) == 2
    assert report["unresolvedRelations"][0]["targetDependencyId"] is None
    assert report["explanation"]["status"] == "NOT_REQUESTED"
    assert report["dependencies"][0]["technicalResult"]["ruleSetVersion"] == report["analysis"]["versions"]["ruleSet"]
    assert report["policyDecisions"][0]["status"] == "REVIEW"
    assert request(url, app=old).status_code == 200
    assert request(BASE, app=old).json()["items"][0]["analysisId"] == created.json()["analysisId"]
    page = request(url+"/dependencies?limit=1", app=old).json()
    page_next = request(url+"/dependencies", app=old, params={"limit": 1, "cursor":page["nextCursor"]}).json()
    assert len(page_next["items"]) == 1 and page_next["nextCursor"] is None
    assert request(url+"/policy", app=old, params={"cursor":page["nextCursor"]}).status_code == 422


def test_invalid_inputs_and_conflict_do_not_create_mixed_inventory(tmp_path, monkeypatch):
    app = create_app(tmp_path / "db.sqlite")
    missing = request(BASE+"/74e67692-9c4f-4b93-8b3c-3fc0ae7da123", app=app)
    assert missing.status_code == 404
    assert request(BASE+"/invalid", app=app).status_code == 422
    assert request(BASE, "POST", app, json={}).status_code == 415
    invalid = request(BASE, "POST", app, files={"manifest": ("package.json", "{")})
    assert invalid.status_code == 422 and invalid.json()["error"]["code"] == "NO_USABLE_INPUT"
    conflict = upload(app, manifest={"dependencies":{"different":"1.0.0"}}, lock=LOCK)
    assert conflict.status_code == 201 and conflict.json()["inputMode"] == "INPUT_CONFLICT"
    assert request(conflict.headers["Location"]+"/dependencies", app=app).json()["items"] == []
    monkeypatch.setenv("OSS_MAX_JSON_BYTES", "10")
    assert upload(app, lock=LOCK).status_code == 413
    assert len(request(BASE, app=app).json()["items"]) == 1


def test_storage_failure_rolls_back_entire_analysis(tmp_path):
    path = tmp_path / "db.sqlite"
    app = create_app(path)
    assert request(BASE, app=app).status_code == 200
    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute("""CREATE TRIGGER reject_report BEFORE INSERT ON reports
                              BEGIN SELECT RAISE(ABORT, 'synthetic failure'); END""")
    failure = upload(app, lock=LOCK)
    assert failure.status_code == 500 and failure.json()["error"]["code"] == "STORAGE_ERROR"
    with closing(sqlite3.connect(path)) as connection:
        for table in ("analyses","dependencies","dependency_edges","license_evidence","compatibility_results","policy_decisions","reports"):
            assert connection.execute(f"SELECT count(*) FROM {table}").fetchone() == (0,)


def test_history_preserves_pinned_versions_and_rejects_cross_analysis_edges(tmp_path):
    path = tmp_path / "db.sqlite"
    older_app = create_app(path)
    older_app.state.rules = RULES
    older = upload(older_app, lock=LOCK)
    older_url = older.headers["location"]
    original = request(older_url + "/report", app=older_app).json()

    newer_app = create_app(path)
    newer = upload(newer_app, lock=LOCK)
    assert request(older_url + "/report", app=newer_app).json() == original
    old_versions, new_versions = older.json()["versions"], newer.json()["versions"]
    assert old_versions["knowledgeBase"] == "kb-1.0.0" and new_versions["knowledgeBase"] == "kb-1.1.0"
    assert old_versions["ruleSet"] != new_versions["ruleSet"]
    assert old_versions["spdxList"] == new_versions["spdxList"]
    assert old_versions["policy"] == new_versions["policy"]

    with newer_app.state.database.connect() as connection:
        foreign_dependency = connection.execute(
            "SELECT id FROM dependencies WHERE analysis_id=?", (newer.json()["analysisId"],),
        ).fetchone()[0]
        with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY"):
            connection.execute(
                """INSERT INTO dependency_edges
                   (id,analysis_id,target_dependency_id,requested_name,kind,status)
                   VALUES ('invalid',?,?,'cross-analysis','RUNTIME','CONFIRMED')""",
                (older.json()["analysisId"], foreign_dependency),
            )


def test_history_ties_and_cursor_isolation_across_restart(tmp_path):
    path = tmp_path / "history.sqlite"
    app = create_app(path)
    ids = [upload(app, lock=LOCK).json()["analysisId"] for _ in range(3)]
    with app.state.database.connect() as db:
        db.execute("UPDATE analyses SET created_at=(SELECT MAX(created_at) FROM analyses)")
        db.commit()
    first = request(BASE, app=app, params={"limit": 2}).json()
    assert first["nextCursor"]
    reopened = create_app(path)
    last = request(BASE, app=reopened, params={"cursor": first["nextCursor"], "limit": 2}).json()
    assert last["nextCursor"] is None
    assert [row["analysisId"] for row in first["items"] + last["items"]] == sorted(ids, reverse=True)
    left, right = (f"{BASE}/{key}/dependencies" for key in ids[:2])
    cursor = request(left, app=reopened, params={"limit": 1}).json()["nextCursor"]
    assert cursor
    for url in (right, BASE):
        assert request(url, app=reopened, params={"cursor": cursor}).status_code == 422
    assert request(left, app=reopened, params={"cursor": first["nextCursor"]}).status_code == 422


def test_failed_second_analysis_keeps_existing_snapshot_and_recovers(tmp_path):
    path = tmp_path / "rollback.sqlite"
    app = create_app(path)
    url = upload(app, lock=LOCK).headers["location"]
    before = request(url + "/report", app=app).json()
    with app.state.database.connect() as db:
        db.execute("""CREATE TRIGGER reject_policy BEFORE INSERT ON policy_decisions
                      BEGIN SELECT RAISE(ABORT, 'synthetic failure'); END""")
    assert upload(app, lock=LOCK).status_code == 500
    reopened = create_app(path)
    assert request(url + "/report", app=reopened).json() == before
    history = request(BASE, app=reopened).json()
    assert [item["analysisId"] for item in history["items"]] == [before["analysis"]["analysisId"]]
    with reopened.state.database.connect() as db:
        assert db.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        assert not db.execute("PRAGMA foreign_key_check").fetchall()
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        db.execute("DROP TRIGGER reject_policy")
    assert upload(reopened, lock=LOCK).status_code == 201
    assert request(url + "/report", app=reopened).json() == before
