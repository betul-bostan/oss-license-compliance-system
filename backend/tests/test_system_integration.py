"""Exercise persisted API snapshots with the project's real npm inputs and offline AI."""

from dataclasses import replace
import json
from pathlib import Path

import pytest

from app.main import create_app
from app.presentation import analyses
from test_analysis_api import BASE, request, upload
from test_explanations import LOCK, OPTIONS, MockProvider, profile

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"


def pages(app, url):
    items, params, seen = [], {"limit": 20}, set()
    while True:
        page = request(url, app=app, params=params)
        assert page.status_code == 200
        data = page.json()
        items.extend(data["items"])
        cursor = data["nextCursor"]
        if cursor is None:
            return items
        assert cursor not in seen
        seen.add(cursor)
        params["cursor"] = cursor


def test_frontend_lock_and_policy_snapshot_survive_restart(tmp_path, monkeypatch):
    path = tmp_path / "integration.sqlite"
    app = create_app(path, explanation_profile=profile())
    manifest = json.loads((FRONTEND / "package.json").read_bytes())
    lock = json.loads((FRONTEND / "package-lock.json").read_bytes())
    created = upload(app, manifest, lock, OPTIONS)
    assert created.status_code == 201
    summary = created.json()
    url = created.headers["location"]
    assert url == BASE + "/" + summary["analysisId"]
    assert summary["inputMode"] == "LOCKED"
    assert request(url, app=app).json() == summary
    report = request(url + "/report", app=app).json()
    deps = pages(app, url + "/dependencies")
    decisions = pages(app, url + "/policy")
    assert deps == report["dependencies"] and decisions == report["policyDecisions"]
    assert len(deps) == len(lock["packages"]) - 1
    assert len({d["dependencyId"] for d in deps}) == len(deps)
    react, = [d for d in deps if d["location"] == "node_modules/react"]
    assert react["resolvedVersion"] == lock["packages"]["node_modules/react"]["version"]
    assert react["role"] == "DIRECT" and react["metadataStatus"] == "NOT_REQUESTED"
    assert react["evidence"][0]["normalizedExpression"] == "MIT"
    assert react["technicalResult"]["status"] == "CONDITIONAL"
    assert react["technicalResult"]["sourceSectionIds"]
    policy, = [p for p in decisions if p["dependencyId"] == react["dependencyId"]]
    assert policy["status"] == "REVIEW"
    assert policy["policyVersion"] == summary["versions"]["policy"]

    changed = replace(analyses.EXAMPLE_POLICY, policy_version="integration-test-v2")
    monkeypatch.setattr(analyses, "EXAMPLE_POLICY", changed)
    restarted = create_app(path, explanation_profile=profile())
    new = upload(restarted, lock=LOCK, options=OPTIONS)
    assert new.json()["versions"]["policy"] == changed.policy_version
    assert request(url + "/report", app=restarted).json() == report
    assert request(url, app=restarted).json() == summary
    assert summary["analysisId"] in {row["analysisId"] for row in pages(restarted, BASE)}


@pytest.mark.parametrize("action,status", [
    ("verified", "SUCCEEDED"), ("outage", "UNAVAILABLE"), ("invented", "REJECTED"),
])
def test_explanation_lifecycle_after_restart(tmp_path, action, status):
    provider = MockProvider(action)
    path = tmp_path / "attempt.sqlite"
    app = create_app(path, explanation_profile=profile(provider))
    url = upload(app, lock=LOCK, options=OPTIONS).headers["location"]
    before = request(url + "/report", app=app).json()
    result = request(url + "/explanations", "POST", app)
    assert result.status_code == 201 and result.json()["status"] == status
    assert (result.json()["explanation"] is not None) == (status == "SUCCEEDED")
    restarted = create_app(path, explanation_profile=profile(provider))
    assert request(url + "/explanations/latest", app=restarted).json() == result.json()
    after = request(url + "/report", app=restarted).json()
    assert after["explanation"] == result.json()
    assert before["analysis"]["aiStatus"] == "NOT_REQUESTED"
    assert after["analysis"] == {**before["analysis"], "aiStatus": status}
    for field in ("dependencies", "policyDecisions"):
        assert after[field] == before[field]
    assert len(provider.sent) == 1
