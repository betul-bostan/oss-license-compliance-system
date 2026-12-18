"""Offline checks for the frozen acceptance cases. No production credentials."""

from dataclasses import replace
import json
import os
import socket
import subprocess

import httpx
import pytest

from app.application.analyze_npm import NoUsableInput, analyze_npm
from app.domain.institution_policy import EXAMPLE_POLICY, EXAMPLE_SCOPE, PolicyPack, evaluate_policy
from app.infrastructure.npm_registry import NpmRegistryClient
from app.main import create_app
from test_ai_publication import TurkishProvider
from test_analysis_api import BASE, request
from test_compatibility import SOURCE, assess, engine
from test_explanations import MockProvider, profile, saved


@pytest.mark.parametrize("lock", [b'{"lockfileVersion":1}', b'{"packages":{"":{}}}', b'{'])
def test_ac003_lock_fallback_and_rejection(lock):
    result = analyze_npm(b'{"name":"example"}', lock)
    assert result.input_mode == "MANIFEST_ONLY"
    assert result.file_statuses[1].reason_code
    with pytest.raises(NoUsableInput) as error:
        analyze_npm(None, lock)
    assert error.value.file_statuses[1] == result.file_statuses[1]


def test_ac006_ac007_no_execution_or_resolution(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("unexpected process or network access")

    for module, key in ((socket, "socket"), (subprocess, "Popen"), (os, "system")):
        monkeypatch.setattr(module, key, forbidden)
    specs = {"range": "^1.0.0", "tag": "latest", "exact": "1.0.0", "local": "file:./a",
             "remote": "https://example.invalid/file.tgz", "repo": "git+https://example.invalid/a.git",
             "work": "workspace:*"}
    manifest = json.dumps({"scripts": {"install": "echo MARKER"}, "dependencies": specs}).encode()
    with NpmRegistryClient(transport=httpx.MockTransport(forbidden)) as client:
        for registry in (None, client):
            result = analyze_npm(manifest, registry=registry)
            assert result.completeness == "PARTIAL"
            assert all(n.resolved_version is None for n in result.inventory.dependencies)
            observed = {r.requested_name: r.declared_spec for r in result.inventory.relations}
            assert observed.keys() == specs.keys()
            for key in ("range", "tag", "exact"):
                assert observed[key] == specs[key]
        private = b'{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{"version":"1.0.0","resolved":"https://private.invalid/a.tgz"}}}'
        node, = analyze_npm(None, private, registry=client).inventory.dependencies
        assert node.metadata_status == "INELIGIBLE"


def test_ac010_version_provenance():
    def registry(request):
        versions = {"/a/latest": "Apache-2.0", "/a/1.0.0": "MIT"}
        return httpx.Response(200, json={"name": "a", "version": "1.0.0", "license": versions[request.url.path]})

    lock = b'{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{"version":"1.0.0","resolved":"https://registry.npmjs.org/a/-/a-1.0.0.tgz"}}}'
    with NpmRegistryClient(transport=httpx.MockTransport(registry)) as client:
        node, = analyze_npm(None, lock, registry=client).inventory.dependencies
    evidence, = [item for item in node.license_evidence if item.source_kind == "REGISTRY"]
    assert (evidence.raw_declaration, evidence.observed_version) == ("MIT", "1.0.0")
    assert evidence.observed_at.tzinfo and evidence.source_ref


def test_ac018_policy_versions_leave_technical_result_unchanged(engine):
    result = assess(engine, "MIT", "GPL-3.0-only", SOURCE)
    original = replace(result.technical)
    rule = replace(EXAMPLE_POLICY.rules[0], technical_statuses=("CONDITIONAL",),
                   rationale="Test ban on conditional reuse", source_ref="fixture-policy#ban")
    changed = evaluate_policy(result.technical, PolicyPack("test-v2", (rule,)), SOURCE, scope=EXAMPLE_SCOPE)
    assert result.policy.status == "REVIEW" and changed.status == "DENY"
    assert changed.policy_version != result.policy.policy_version
    assert changed.rationale == rule.rationale and changed.policy_sources == (rule.source_ref,)
    assert result.technical == original


def test_ac023_two_adapters_one_snapshot(tmp_path):
    first, second = MockProvider(), TurkishProvider()
    app, url = saved(tmp_path, profile(first))
    before = request(url + "/report", app=app).json()
    for adapter in (first, second):
        app = create_app(tmp_path / "db.sqlite", explanation_profile=profile(adapter))
        attempt = request(url + "/explanations", "POST", app).json()
        assert attempt["status"] == "SUCCEEDED"
        report = request(url + "/report", app=app).json()
        for field in ("dependencies", "policyDecisions"):
            assert report[field] == before[field]
    assert len(first.sent) == len(second.requests) == 1
    assert first.sent[0].data == second.requests[0]


def test_ac028_no_private_markers_in_provider_logs_or_history(tmp_path, caplog):
    caplog.set_level("DEBUG")
    provider = MockProvider()
    app, url = saved(tmp_path, profile(provider))
    assert request(url + "/explanations", "POST", app).json()["status"] == "SUCCEEDED"
    history = request(BASE, app=app)
    assert history.status_code == 200 and url.split("/")[-1] in history.text
    for output in (caplog.text, history.text, provider.sent[0].data):
        assert "private-sample" not in output and "internal.invalid" not in output


def test_ac029_exhausted_budget_and_missing_tariff(tmp_path):
    provider = MockProvider()
    with pytest.raises(ValueError, match="Invalid explanation budget"):
        profile(provider, tariff_ref="")
    app, url = saved(tmp_path, profile(provider))
    assert request(url + "/explanations", "POST", app).json()["status"] == "SUCCEEDED"
    # MockProvider reports exactly 70 micro-units for the first attempt.
    restarted = create_app(tmp_path / "db.sqlite", explanation_profile=profile(provider, budget_micros=70))
    denied = request(url + "/explanations", "POST", restarted).json()
    assert denied["status"] == "BLOCKED" and denied["reasonCode"] == "BUDGET_EXCEEDED"
    assert len(provider.sent) == 1
