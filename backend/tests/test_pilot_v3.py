"""Exploratory-v3 only. No live transport or real ledger."""
import csv
import json
import sqlite3
from contextlib import closing

import httpx
import pytest

import pilot
import pilot_batch
from app.application.llm_port import OUTPUT_SCHEMA, ProviderError
from app.infrastructure import gemini_provider
from pilot_arms import PilotGemini, evaluate


@pytest.fixture
def kb():
    with closing(sqlite3.connect(":memory:")) as memory:
        yield pilot.reader(memory)


def response(text):
    return httpx.Response(200, json={"modelVersion": pilot.GEMINI_MODEL,
        "usageMetadata": {"promptTokenCount": 200, "candidatesTokenCount": 40},
        "candidates": [{"finishReason": "STOP", "content": {"role": "model", "parts": [{"text": text}]}}]})


def b_answer(**changes):
    obj = dict(technical="UNKNOWN", policy="REVIEW", abstain=True, text="", claims=[])
    obj.update(changes)
    return json.dumps(obj)


def test_prompt_isolation_and_wire_schema(kb):
    row = pilot.inputs()["EV09-03"]
    req, context = pilot.prepare(row, None, "B")
    assert context is None
    assert set(json.loads(req.data)) == {"license", "target", "version", "facts"}
    body = PilotGemini("fake")._payload(req)
    instruction = body["systemInstruction"]["parts"][0]["text"]
    assert "abstain" in instruction and "text=iddialar" not in instruction
    assert not any(x in json.dumps(body) for x in ("EV09-", "EVAL-", "SRC-", "sources", "choices", "policyCounts"))
    schema = body["generationConfig"]["responseFormat"]["text"]["schema"]
    assert set(schema["required"]) == {"claims", "text", "abstain", "technical", "policy"}
    assert schema["properties"]["abstain"]["type"] == "boolean"
    claims = schema["properties"]["claims"]
    assert claims["maxItems"] == 16 and not claims.get("minItems")
    ids = claims["items"]["properties"]["sectionIds"]
    assert ids["minItems"] == ids["maxItems"] == 1
    hybrid, _ = pilot.prepare(row, kb, "C")
    assert "sources" in json.loads(hybrid.data)
    assert PilotGemini("fake")._payload(hybrid)["generationConfig"]["responseFormat"]["text"]["schema"] == OUTPUT_SCHEMA
    assert "abstain" not in OUTPUT_SCHEMA["properties"]


@pytest.mark.parametrize("raw", [
    b_answer(text="iddialar"), b_answer(abstain=False), b_answer(abstain="true"),
    b_answer(abstain=False, text="iddialar", claims=[{"text": "iddialar", "sectionIds": ["GPL-3.0-only|3.0|6"]}]),
    b_answer(abstain=False, text="X", claims=[{"text": "X", "sectionIds": ["GPL-3.0-only|3.0|99999"]}]),
    b_answer(abstain=False, text="X", claims=[{"text": "X", "sectionIds": []}]),
    b_answer(claims=[{"text": "x", "sectionIds": []}]),
])
def test_invalid_or_placeholder_claim_is_not_abstention(raw, kb):
    record = {}
    with pytest.raises(ValueError):
        evaluate(raw, None, pilot.inputs()["EV09-03"], kb, record)
    assert "payload" not in record and record.get("validation_detail") != "ABSTAINED"


def test_cannot_override_hybrid_decisions(kb):
    row = pilot.inputs()["EV09-03"]
    req, context = pilot.prepare(row, kb, "C")
    data = json.loads(req.data)
    claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in data["sources"]]
    record = {"technical": "CONDITIONAL", "policy": "REVIEW"}
    with pytest.raises(ValueError):
        evaluate(json.dumps(dict(text="\n".join(c["text"] for c in claims), claims=claims,
                                 technical="COMPATIBLE", policy="ALLOW")), context, row, kb, record)
    assert (record["technical"], record["policy"]) == ("CONDITIONAL", "REVIEW")
    assert "payload" not in record


@pytest.mark.parametrize("elapsed", [21, 46])
def test_academic_deadline_only(monkeypatch, elapsed):
    now = [0]
    monkeypatch.setattr(gemini_provider, "monotonic", lambda: now[0])
    req, _ = pilot.prepare(pilot.inputs()["EV09-03"], None, "B")

    def slow(request):
        assert request.extensions["timeout"]["read"] == 45
        now[0] += elapsed
        return response(b_answer())

    assert gemini_provider.GeminiProvider("fake")._timeout == 20
    service = PilotGemini("fake", transport=httpx.MockTransport(slow))
    if elapsed < 45:
        assert service.explain(req).candidate == b_answer()
    else:
        with pytest.raises(ProviderError) as exc:
            service.explain(req)
        assert exc.value.code == "PROVIDER_TIMEOUT"


@pytest.mark.parametrize("line", [
    "", "CLOSE EV09-02-C-1", "CLOSE EV09-02-C-1 FREE UNKNOWN ESTIMATE 4 3500",
    "CLOSE EV09-01-B-1 FREE ZERO_COST ESTIMATE 4 3500",
    "CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE 247 3500",
    "CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE 4 120000",
])
def test_unsafe_closure_refused(line, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: line)
    with pytest.raises(ValueError):
        pilot_batch.confirm_closure("EV09-02-C-1", 3)


def test_mixed_history_reconcile_and_resume(tmp_path, monkeypatch, kb):
    path = tmp_path / "mixed.sqlite3"
    monkeypatch.setattr(pilot, "LEDGER", path)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    clock = [1800000000]
    monkeypatch.setattr(pilot, "time", lambda: clock[0])
    monkeypatch.setattr(pilot_batch, "time", lambda: clock[0])
    monkeypatch.setattr(pilot_batch, "monotonic", lambda: clock[0])
    monkeypatch.setattr(pilot_batch, "sleep", lambda seconds: clock.__setitem__(0, clock[0]+seconds))
    with closing(sqlite3.connect(path)) as db:
        pilot.init(db)
        with pytest.raises(ValueError, match="MISSING_HISTORY"):
            pilot.preflight(path, kb, legacy=pilot.LEGACY)
        for i, slot in enumerate(sorted(pilot.LEGACY)):
            started = clock[0] - 600 + 70*i
            row = dict(protocol="exploratory-v2", started=started, daily_cap=249, sent=True,
                       state="REJECTED", technical="COMPATIBLE" if i == 0 else "INCOMPATIBLE",
                       policy="REVIEW" if i == 0 else "DENY", input_tokens=170, candidate_schema=False)
            if slot.endswith("C-1"):
                row = dict(protocol="exploratory-v2", started=started, daily_cap=249,
                           state="UNCERTAIN", sent=None, error="PROVIDER_TIMEOUT")
            db.execute("INSERT INTO attempts VALUES(?,?,?,?,?)",
                       (slot, pilot.PROJECT, started, started+20, json.dumps(row)))
        db.commit()
        with pytest.raises(ValueError, match="CHECK_RESERVATION"):
            pilot.preflight(path, kb, legacy=pilot.LEGACY)
    monkeypatch.setattr("sys.argv", ["pilot.py", "reconcile"])
    monkeypatch.setattr("builtins.input", lambda _: "CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE 1 2547")
    with pytest.raises(ValueError, match="STALE_USAGE"):
        pilot.main()
    monkeypatch.setattr("builtins.input", lambda _: "CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE 4 90000")
    with pytest.raises(ValueError, match="TOKEN_HEADROOM"):
        pilot.main()
    monkeypatch.setattr("builtins.input", lambda _: "CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE 4 3500")
    pilot.main()
    assert pilot.preflight(path, kb, legacy=pilot.LEGACY)["waiting"] == 27
    with pytest.raises(ValueError, match="NOT_READY"):
        pilot.main()
    for k, v in {"GEMINI_API_KEY": "mock-only", "OSS_AI_MODEL": pilot.GEMINI_MODEL,
                 "OSS_AI_PROVIDER": "gemini", "OSS_AI_BUDGET_MICROS": "0"}.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr("sys.argv", ["pilot.py", "auto"])
    monkeypatch.setattr("builtins.input", lambda _: "RUN FREE EXACT 1 19904 27")
    calls = []

    def reply(request):
        with closing(sqlite3.connect(path)) as conn:
            calls.append(conn.execute("SELECT slot FROM attempts WHERE ended IS NULL").fetchone()[0])
        data = json.loads(json.loads(request.content)["contents"][0]["parts"][0]["text"])
        if "sources" in data:
            claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in data["sources"]]
            return response(json.dumps({"claims": claims, "text": "\n".join(c["text"] for c in claims)}))
        return response(b_answer())

    monkeypatch.setattr(pilot, "PilotGemini", lambda key: PilotGemini(key, transport=httpx.MockTransport(reply)))
    pilot.main()
    assert calls[0] == "EV09-03-B-1" and len(calls) == len(set(calls)) == 27
    assert not set(calls) & pilot.LEGACY
    pilot.main()
    assert len(calls) == 27
    folder = tmp_path / "pilot-export-v3"
    with (folder / "observations.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert sum(r["protocol"] == "exploratory-v2" for r in rows) == 3
    assert sum(r["protocol"] == "exploratory-v3" for r in rows) == 27
    assert sum(r["state"] == "ABSTAINED" for r in rows) == 16
    closed, = [r for r in rows if r["state"] == "CLOSED_UNKNOWN"]
    assert closed["original_state"] == "UNCERTAIN" and closed["closure_basis"] == "LOCAL_ESTIMATE"
    assert closed["error"] == "PROVIDER_TIMEOUT" and closed["sent"] == ""
    for version, total in [("v2", "2"), ("v3", "16")]:
        with (folder / f"metrics-exploratory-{version}.csv").open() as stream:
            metrics = {r["metric"]: r for r in csv.DictReader(stream) if r["arm"] == "B"}
        assert metrics["technical"]["denominator"] == total
        assert metrics["publication"]["numerator"] == "0"
        if version == "v3":
            assert metrics["abstention"]["numerator"] == "16"
            assert metrics["schema"]["denominator"] == metrics["candidate_schema"]["denominator"] == "0"
