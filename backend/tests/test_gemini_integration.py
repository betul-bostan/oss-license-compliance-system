"""Only local HTTP transports and temporary databases are used in these tests."""

import asyncio
from dataclasses import replace
import json
from pathlib import Path

import httpx
import pytest

from app import gemini_check
from app.application.llm_port import OUTPUT_SCHEMA, ProviderError
from app.application.rag_context import retrieve_passages
from app.infrastructure.gemini_provider import GEMINI_MODEL, URL, GeminiProvider
from app.infrastructure.provider_configuration import gemini_profile, live_profile
from app.infrastructure.sqlite_explanations import SqliteExplanationStore
from app.main import create_app
from test_analysis_api import request, upload
from test_explanations import OPTIONS, saved


@pytest.fixture
def free(monkeypatch):
    for key, value in {
        "OSS_AI_PROVIDER": "gemini", "OSS_AI_MODEL": GEMINI_MODEL, "GEMINI_API_KEY": "offline-test",
        "OSS_GEMINI_FREE_VERIFIED": "1", "OSS_GEMINI_QUOTA_VERIFIED": "1",
        "OSS_AI_BUDGET_MICROS": "0", "OSS_AI_CONTEXT_LIMIT": "24000", "OSS_AI_OUTPUT_TOKENS": "4096",
    }.items():
        monkeypatch.setenv(key, value)
    return live_profile()


@pytest.mark.parametrize("key,value", [
    ("OSS_GEMINI_FREE_VERIFIED", "0"), ("OSS_GEMINI_QUOTA_VERIFIED", "0"),
    ("GEMINI_API_KEY", ""), ("OSS_AI_MODEL", "other"), ("OSS_AI_BUDGET_MICROS", "1"),
])
def test_closed_gates(free, monkeypatch, key, value):
    monkeypatch.setenv(key, value)
    with pytest.raises(ProviderError) as exc:
        live_profile()
    assert exc.value.not_sent


def simulated(free, calls, mode="success"):
    def handle(req):
        assert req.method == "POST" and str(req.url) == URL
        assert req.headers["x-goog-api-key"] == "offline-test"
        assert b"offline-test" not in req.content and b"private-sample" not in req.content
        body = json.loads(req.content)
        assert body["generationConfig"]["responseFormat"]["text"] == {
            "mimeType": "APPLICATION_JSON", "schema": OUTPUT_SCHEMA,
        }
        sources = json.loads(body["contents"][0]["parts"][0]["text"])["sources"]
        calls.append(sources)
        if mode == "timeout":
            raise httpx.ReadTimeout("offline")
        if mode == "bad_envelope":
            return httpx.Response(200, content=b"{")
        if isinstance(mode, int):
            return httpx.Response(mode, headers={"location": "https://invalid.example"}, text="private response")
        claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in sources]
        if mode == "citation":
            claims[0]["sectionIds"] = ["unknown"]
        if mode == "override":
            claims[0]["text"] = "Karar ALLOW"
        candidate = {"claims": claims, "text": "\n".join(c["text"] for c in claims)}
        if mode == "schema":
            candidate["policy"] = "ALLOW"
        answer = "{" if mode == "bad_json" else json.dumps(candidate)
        return httpx.Response(200, json={
            "modelVersion": GEMINI_MODEL, "usageMetadata": {"promptTokenCount": 500, "candidatesTokenCount": 120},
            "candidates": [{"finishReason": "MAX_TOKENS" if mode == "partial" else "STOP",
                            "content": {"role": "model", "parts": [{"text": answer}]}}],
        })
    return replace(free, provider=GeminiProvider("offline-test", transport=httpx.MockTransport(handle)))


@pytest.mark.parametrize("mode,status,reason", [
    (503, "UNAVAILABLE", "PROVIDER_UNAVAILABLE"),
    ("bad_envelope", "REJECTED", "PROVIDER_INVALID_RESPONSE"),
    ("bad_json", "REJECTED", "INVALID_OUTPUT_SCHEMA"),
    (429, "UNAVAILABLE", "PROVIDER_QUOTA"), (403, "UNAVAILABLE", "PROVIDER_ACCESS_UNAVAILABLE"),
    (302, "UNAVAILABLE", "PROVIDER_UNAVAILABLE"), ("timeout", "UNAVAILABLE", "PROVIDER_TIMEOUT"),
    ("partial", "REJECTED", "PROVIDER_INVALID_RESPONSE"), ("citation", "REJECTED", "INVALID_CITATION"),
    ("override", "REJECTED", "UNSUPPORTED_CLAIM"), ("schema", "REJECTED", "INVALID_OUTPUT_SCHEMA"),
])
def test_failure_keeps_report_and_limits_retries(tmp_path, free, mode, status, reason):
    calls = []
    app, url = saved(tmp_path, simulated(free, calls, mode))
    before = request(url + "/report", app=app).json()
    attempt = request(url + "/explanations", "POST", app).json()
    assert (attempt["status"], attempt["reasonCode"], attempt["explanation"]) == (status, reason, None)
    assert "private response" not in json.dumps(attempt)
    after = request(url + "/report", app=app).json()
    assert after["dependencies"] == before["dependencies"]
    assert after["policyDecisions"] == before["policyDecisions"]
    assert request(url + "/explanations", "POST", app).json()["reasonCode"] == "LOCAL_REQUEST_LIMIT"
    assert len(calls) == 1


def test_full_lock_preserves_all_passages_in_one_request(tmp_path, free):
    calls = []
    app = create_app(tmp_path / "real.sqlite", explanation_profile=simulated(free, calls))
    root = Path(__file__).resolve().parents[2] / "frontend"
    files = [json.loads((root / name).read_bytes()) for name in ("package.json", "package-lock.json")]
    url = upload(app, *files, options=OPTIONS).headers["location"]
    with SqliteExplanationStore(app.state.database).snapshot(url.split("/")[-1]) as (snapshot, reader):
        passages = retrieve_passages(reader, snapshot.knowledge_version, snapshot.section_ids)
        expected = {p.section.section_id: p.section.passage for p in passages}
        assert len(expected) > len(snapshot.section_ids)
    before = request(url + "/report", app=app).json()
    result = request(url + "/explanations", "POST", app).json()
    assert result["status"] == "SUCCEEDED"
    sources, = calls
    assert len(sources) == len(expected)
    assert {s["sectionId"]: s["passage"] for s in sources} == expected
    assert all(len(s["choices"]) == 1 for s in sources)
    claims = result["explanation"]["claims"]
    assert {c["citations"][0]["sectionId"] for c in claims} == set(expected)
    assert any("MIT telif" in c["text"] for c in claims)
    after = request(url + "/report", app=app).json()
    assert after["dependencies"] == before["dependencies"]
    assert after["policyDecisions"] == before["policyDecisions"]
    assert b"offline-test" not in app.state.database.path.read_bytes()


def test_small_probe_offline(tmp_path, free, monkeypatch, capsys):
    calls = []
    monkeypatch.setattr(gemini_check, "__file__", str(tmp_path / "app" / "gemini_check.py"))
    monkeypatch.setattr(gemini_check, "gemini_profile", lambda: simulated(free, calls))
    assert asyncio.run(gemini_check.check())
    assert not asyncio.run(gemini_check.check())
    output = capsys.readouterr().out
    assert "SUCCEEDED" in output and "LOCAL_REQUEST_LIMIT" in output and "offline-test" not in output
    assert len(calls) == 1


def test_probe_cannot_use_a_disabled_or_paid_provider(free, monkeypatch):
    for provider in ("disabled", "openai"):
        monkeypatch.setenv("OSS_AI_PROVIDER", provider)
        with pytest.raises(ProviderError, match="PROVIDER_NOT_ENABLED"):
            gemini_profile()


def test_tight_quota_does_not_split_or_drop_required_sources(tmp_path, free):
    calls = []
    app, url = saved(tmp_path, replace(simulated(free, calls), context_limit=4200))
    before = request(url + "/report", app=app).json()
    result = request(url + "/explanations", "POST", app).json()
    assert (result["status"], result["reasonCode"]) == ("BLOCKED", "CONTEXT_LIMIT")
    after = request(url + "/report", app=app).json()
    assert after["explanation"] == result and result["explanation"] is None
    assert after["dependencies"] == before["dependencies"]
    assert after["policyDecisions"] == before["policyDecisions"]
    assert not calls


def test_web_profile_retains_verified_report_and_quota_on_restart(tmp_path, free, monkeypatch):
    calls = []
    transport_provider = simulated(free, calls).provider
    monkeypatch.setattr("app.infrastructure.provider_configuration.GeminiProvider",
                        lambda key, timeout: transport_provider)
    app, url = saved(tmp_path)
    before = request(url + "/report", app=app).json()
    attempt = request(url + "/explanations", "POST", app).json()
    assert attempt["status"] == "SUCCEEDED"
    monkeypatch.setenv("OSS_AI_PROVIDER", "disabled")
    reopened = create_app(app.state.database.path)
    report = request(url + "/report", app=reopened).json()
    assert report["explanation"] == request(url + "/explanations/latest", app=reopened).json() == attempt
    assert before["analysis"]["aiStatus"] == "NOT_REQUESTED"
    assert report["analysis"] == {**before["analysis"], "aiStatus": "SUCCEEDED"}
    for field in ("dependencies", "policyDecisions"):
        assert report[field] == before[field]
    monkeypatch.setenv("OSS_AI_PROVIDER", "gemini")
    assert request(url + "/explanations", "POST", reopened).json()["reasonCode"] == "LOCAL_REQUEST_LIMIT"
    assert len(calls) == 1
