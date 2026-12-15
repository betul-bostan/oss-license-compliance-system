from contextlib import closing
from dataclasses import replace
from datetime import UTC, datetime, timedelta
import json
import sqlite3

import httpx
import pytest

from app.application.explanation_profile import ExplanationProfile
from app.application.llm_port import ExplanationRequest, ProviderAnswer, ProviderError
from app.infrastructure.explanation_attempts import finish, reserve, retire_abandoned
from app.infrastructure.openai_provider import OpenAIProvider
from app.main import create_app
from test_analysis_api import BASE, request, upload

OPTIONS = {"usageContext":{"targetLicenseExpression":"GPL-3.0-only","integration":"COMBINED","distribution":["DISTRIBUTED"]}}
LOCK = {"lockfileVersion":3,"packages":{
    "":{"dependencies":{"private-sample":"1.0.0","second":"1.0.0"}},
    "node_modules/private-sample":{"version":"1.0.0","license":"MIT","resolved":"https://internal.invalid/private-sample/-/private-sample-1.0.0.tgz"},
    "node_modules/second":{"version":"1.0.0","license":"MIT"},
}}


class MockProvider:
    provider_id = "mock"
    model_id = "mock-local"

    def __init__(self, action="verified"):
        self.action = action
        self.sent = []

    def explain(self, query):
        self.sent.append(query)
        if self.action == "outage":
            raise ProviderError("PROVIDER_TIMEOUT")
        data = json.loads(query.data)
        claims = [{"text": row["passage"], "sectionIds": [row["sectionId"]]} for row in data["sources"]]
        if self.action == "unsupported":
            claims[0]["text"] = "Todo el proyecto queda autorizado."
        if self.action == "invented":
            claims[0]["sectionIds"] = ["00000000-0000-0000-0000-000000000001"]
        if self.action == "omit_related":
            claims = [
                claim for source, claim in zip(data["sources"], claims, strict=True)
                if source["spdxId"] == "GPL-3.0-only" and source["sectionKey"] == "5"
            ]
            assert len(claims) == 1
        result = {"text": "\n".join(claim["text"] for claim in claims), "claims": claims}
        if self.action == "override":
            result["policyDecision"] = "ALLOW"
        if self.action == "modify_summary":
            result["text"] = "The application is compliant."
        return ProviderAnswer(json.dumps(result), 100, 60, 70)


def profile(provider=None, **changes):
    date = datetime.now(UTC)
    return replace(ExplanationProfile(
        provider or MockProvider(), 100000, "USD", "test-tariff", date-timedelta(days=1), date+timedelta(days=1),
        100000, 500000,
    ), **changes)


def saved(tmp_path, config=None):
    app = create_app(tmp_path / "db.sqlite", explanation_profile=config)
    created = upload(app, lock=LOCK, options=OPTIONS)
    assert created.status_code == 201, created.text
    return app, created.headers["location"]


def test_verified_mock_response_deduplicates_sections_and_keeps_core_decisions(tmp_path):
    provider = MockProvider()
    app, url = saved(tmp_path, profile(provider))
    before = request(url+"/report", app=app).json()
    assert before["analysis"]["versions"]["knowledgeBase"] == "kb-1.1.0"
    assert {d["technicalResult"]["status"] for d in before["dependencies"]} == {"CONDITIONAL"}
    assert {d["status"] for d in before["policyDecisions"]} == {"REVIEW"}
    response = request(url+"/explanations", "POST", app)
    assert response.status_code == 201 and response.json()["status"] == "SUCCEEDED", response.text
    query, = provider.sent
    assert "private-sample" not in query.data and "internal.invalid" not in query.data
    data = json.loads(query.data)
    ids = [item["sectionId"] for item in data["sources"]]
    assert len(ids) == len(set(ids)) == 4
    assert "$" not in query.data
    assert any(len(item["passage"]) > 300 for item in data["sources"])
    after = request(url+"/report", app=app).json()
    assert before["dependencies"] == after["dependencies"]
    assert before["policyDecisions"] == after["policyDecisions"]
    assert request(url+"/explanations/latest", app=app).json() == response.json()
    with closing(sqlite3.connect(tmp_path / "db.sqlite")) as connection:
        assert connection.execute("SELECT count(*) FROM ai_citations").fetchone()[0] == 4
        assert connection.execute("SELECT actual_cost_micros FROM ai_attempts").fetchone()[0] == 70


@pytest.mark.parametrize(
    ("action","status","reason"),
    [
        ("outage","UNAVAILABLE","PROVIDER_TIMEOUT"),
        ("invented","REJECTED","INVALID_CITATION"),
        ("unsupported","REJECTED","UNSUPPORTED_CLAIM"),
        ("omit_related","REJECTED","UNSUPPORTED_CLAIM"),
        ("override","REJECTED","INVALID_OUTPUT_SCHEMA"),
        ("modify_summary","REJECTED","DECISION_MISMATCH"),
    ],
)
def test_provider_failure_or_manipulation_leaves_report_accessible(tmp_path, action, status, reason):
    app, url = saved(tmp_path, profile(MockProvider(action)))
    initial = request(url+"/report", app=app).json()
    answer = request(url+"/explanations", "POST", app).json()
    assert (answer["status"], answer["reasonCode"], answer["explanation"]) == (status, reason, None)
    report = request(url+"/report", app=app).json()
    assert report["reportId"] == initial["reportId"]
    assert report["dependencies"] == initial["dependencies"]
    assert report["policyDecisions"] == initial["policyDecisions"]
    assert report["explanation"]["status"] == status


@pytest.mark.parametrize(
    ("mode","reason"),
    [
        ("limit","CONTEXT_LIMIT"),
        ("budget","BUDGET_EXCEEDED"),
        ("wrong-version","SOURCE_UNAVAILABLE"),
        ("wrong-document-version","SOURCE_UNAVAILABLE"),
        ("missing","SOURCE_UNAVAILABLE"),
        ("missing-exception","SOURCE_UNAVAILABLE"),
        ("integrity","SOURCE_INTEGRITY_FAILURE"),
        ("reference","SOURCE_UNAVAILABLE"),
        ("historic","INSUFFICIENT_SOURCE_PASSAGE"),
    ],
)
def test_rag_preconditions_block_provider(tmp_path, mode, reason):
    provider = MockProvider()
    config = profile(provider, **({"context_limit":8192, "output_tokens":7000} if mode=="limit" else
                                  {"budget_micros":1} if mode=="budget" else {}))
    app, url = saved(tmp_path, config)
    with closing(sqlite3.connect(tmp_path / "db.sqlite")) as connection, connection:
        if mode == "wrong-version":
            connection.execute("UPDATE analyses SET knowledge_version='unknown'")
        if mode == "wrong-document-version":
            connection.execute("UPDATE license_entries SET document_version='unknown' WHERE spdx_id='MIT'")
        if mode == "missing":
            connection.execute("DELETE FROM license_sections WHERE section_key='permission-notice'")
        if mode == "integrity":
            connection.execute("UPDATE license_sections SET passage='modified' WHERE section_key='permission-notice'")
        if mode == "reference":
            connection.execute("UPDATE license_sections SET cross_refs='[]' WHERE section_key='5'")
        if mode == "missing-exception":
            from app.domain.knowledge import RAG_KNOWLEDGE_VERSION, SectionKey
            from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader
            note = SqliteKnowledgeReader(connection).read_section(
                RAG_KNOWLEDGE_VERSION, SectionKey("Linux-syscall-note", "unversioned-v3.29.0", "note"),
            )
            connection.execute("UPDATE compatibility_results SET source_section_ids=?", (json.dumps([note.section_id]),))
            connection.execute("DELETE FROM license_sections WHERE id=?", (note.section_id,))
        if mode == "historic":
            from app.domain.knowledge import KNOWLEDGE_VERSION, SectionKey
            from app.infrastructure.sqlite_knowledge import SqliteKnowledgeReader
            old_id = SqliteKnowledgeReader(connection).read_section(
                KNOWLEDGE_VERSION, SectionKey("MIT", "unversioned-v3.29.0", "permission-notice"),
            ).section_id
            connection.execute("UPDATE analyses SET knowledge_version=?", (KNOWLEDGE_VERSION,))
            connection.execute("UPDATE compatibility_results SET source_section_ids=?", (json.dumps([old_id]),))
    response = request(url+"/explanations", "POST", app)
    assert (response.json()["status"], response.json()["reasonCode"]) == ("BLOCKED", reason), response.text
    assert provider.sent == []
    assert request(url+"/report", app=app).status_code == 200


def test_unconfigured_provider_and_body_are_blocked(tmp_path, monkeypatch):
    monkeypatch.setenv("OSS_AI_PROVIDER", "disabled")
    app, url = saved(tmp_path)
    rejected = request(url+"/explanations", "POST", app, json={"model":"different"})
    assert rejected.status_code == 422
    assert request(url+"/explanations/latest", app=app).json()["status"] == "NOT_REQUESTED"
    assert request(url+"/explanations", "POST", app).json()["reasonCode"] == "PROVIDER_NOT_ENABLED"


def test_live_profile_checks_approvals_and_conservative_rates_without_network(monkeypatch):
    from app.infrastructure.provider_configuration import live_profile

    for key, value in {
        "OSS_AI_PROVIDER": "openai", "OSS_AI_MODEL": "gpt-6-luna", "OSS_AI_ACCESS_VERIFIED": "0",
        "OSS_AI_MODEL_VERIFIED": "1", "OSS_AI_COST_VERIFIED": "1", "OPENAI_API_KEY": "test-only-header-value",
        "OSS_AI_BUDGET_MICROS": "9000", "OSS_AI_TARIFF_REF": "mock-tariff",
        "OSS_AI_PERIOD_START": "2026-12-01T00:00:00+00:00", "OSS_AI_PERIOD_END": "2027-01-01T00:00:00+00:00",
        "OSS_AI_INPUT_MAX_RATE_MICROS": "100000", "OSS_AI_OUTPUT_MAX_RATE_MICROS": "500000",
    }.items():
        monkeypatch.setenv(key, value)
    with pytest.raises(ProviderError, match="PROVIDER_APPROVAL_REQUIRED"):
        live_profile()
    monkeypatch.setenv("OSS_AI_ACCESS_VERIFIED", "1")
    with pytest.raises(ProviderError, match="PROVIDER_BUDGET_UNVERIFIED"):
        live_profile()
    monkeypatch.setenv("OSS_AI_INPUT_MAX_RATE_MICROS", "250000")
    assert live_profile().provider.model_id == "gpt-6-luna"


def test_uncertain_reservation_and_late_completion_are_accounted_conservatively(tmp_path):
    provider = MockProvider()
    config = profile(provider, budget_micros=500)
    app, url = saved(tmp_path, config)
    key = url.rsplit("/", 1)[-1]
    database = app.state.database
    with database.connect() as connection:
        pending, _ = reserve(connection, key, config, 500)
    assert request(url+"/explanations", "POST", app).status_code == 409
    with database.connect() as connection:
        assert retire_abandoned(connection, before=datetime.now(UTC)+timedelta(seconds=1)) == 1
        assert retire_abandoned(connection, before=datetime.now(UTC)+timedelta(seconds=1)) == 0
        late = finish(connection, key, pending, status="SUCCEEDED", payload={"text":"late"})
        assert late["status"] == "UNAVAILABLE" and late["explanation"] is None
    assert request(url+"/explanations", "POST", app).json()["reasonCode"] == "BUDGET_EXCEEDED"
    assert provider.sent == []


def test_provider_api_key_only_in_https_header_and_invalid_response_is_typed():
    seen = []
    test_key = "test-only-header-value"

    def handler(call):
        seen.append(call)
        messages = [{"type":"message","role":"assistant","content":[{"type":"output_text","text":"{}"}]}]
        return httpx.Response(200, json={"status":"completed","model":"gpt-6-luna","output":messages,
                                         "usage":{"input_tokens":7,"output_tokens":4}})
    provider = OpenAIProvider(test_key, transport=httpx.MockTransport(handler))
    answer = provider.explain(ExplanationRequest("public passages", 200))
    call, = seen
    assert str(call.url) == "https://api.openai.com/v1/responses"
    assert call.headers["Authorization"] == "Bearer " + test_key and test_key.encode() not in call.content
    config = json.loads(call.content)
    assert config["store"] is False and "tools" not in config
    assert config["text"]["format"]["strict"] is True
    assert (answer.input_tokens, answer.output_tokens, answer.actual_cost_micros) == (7,4,None)


@pytest.mark.parametrize(("status","code"), [(403,"PROVIDER_ACCESS_UNAVAILABLE"), (429,"PROVIDER_QUOTA"), (503,"PROVIDER_UNAVAILABLE")])
def test_adapter_http_errors_never_expose_provider_body(status, code):
    provider = OpenAIProvider(
        "test-only-header-value",
        transport=httpx.MockTransport(lambda _: httpx.Response(status, text="synthetic private detail")),
    )
    with pytest.raises(ProviderError, match=f"^{code}$"):
        provider.explain(ExplanationRequest("public", 20))
