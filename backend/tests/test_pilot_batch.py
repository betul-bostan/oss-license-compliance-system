"""No network or real credentials. Exercise the full CLI against a disposable ledger."""
from contextlib import closing
import csv
import json
import sqlite3

import httpx
import pytest

import pilot
import pilot_batch
from pilot_arms import PilotGemini


@pytest.fixture
def batch(tmp_path, monkeypatch):
    path = tmp_path / "pilot.sqlite3"
    with closing(sqlite3.connect(path)) as db:
        pilot.init(db)
    monkeypatch.setattr(pilot, "LEDGER", path)
    monkeypatch.setattr(pilot, "LEGACY", set())
    monkeypatch.setattr("sys.argv", ["pilot.py", "auto"])
    for name, value in {"OSS_AI_PROVIDER": "gemini", "OSS_AI_MODEL": pilot.GEMINI_MODEL,
                        "GEMINI_API_KEY": "mock-only", "OSS_AI_BUDGET_MICROS": "0",
                        "OSS_AI_CONTEXT_LIMIT": "24000", "OSS_AI_OUTPUT_TOKENS": "4096"}.items():
        monkeypatch.setenv(name, value)
    clock = [1800000000]
    calls, prompts = [], []
    for module in (pilot, pilot_batch):
        monkeypatch.setattr(module, "time", lambda: clock[0])
        monkeypatch.setattr(module, "monotonic", lambda: clock[0])

    def advance(seconds):
        assert seconds >= 60
        clock[0] += seconds

    monkeypatch.setattr(pilot_batch, "sleep", advance)

    def run(line, response):
        def confirm(question):
            prompts.append(question)
            return line

        def respond(request):
            assert request.url.host == "generativelanguage.googleapis.com"
            with closing(sqlite3.connect(path)) as db:
                slot, = db.execute("SELECT slot FROM attempts WHERE ended IS NULL").fetchone()
            calls.append((slot, clock[0]))
            clock[0] += 2
            return response(request)

        monkeypatch.setattr("builtins.input", confirm)
        monkeypatch.setattr(pilot, "PilotGemini", lambda key: PilotGemini(key, transport=httpx.MockTransport(respond)))
        pilot.main()

    return run, calls, prompts, tmp_path / "pilot-export-v3"


def answer(text, tokens=400):
    return httpx.Response(200, json={"modelVersion": pilot.GEMINI_MODEL,
        "usageMetadata": {"promptTokenCount": tokens, "candidatesTokenCount": 35},
        "candidates": [{"finishReason": "STOP", "content": {"role": "model", "parts": [{"text": text}]}}]})


def valid(request):
    data = json.loads(json.loads(request.content)["contents"][0]["parts"][0]["text"])
    if "sources" in data:
        claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in data["sources"]]
        return answer(json.dumps({"text": "\n".join(c["text"] for c in claims), "claims": claims}))
    return answer(json.dumps({"technical": "UNKNOWN", "policy": "REVIEW", "abstain": False, "text": "sample",
                             "claims": [{"text": "sample", "sectionIds": ["MIT|unversioned-v3.29.0|permission-notice"]}]}))


def test_auto_export_once_and_no_replay(batch, capsys):
    run, calls, prompts, folder = batch
    run("RUN FREE ESTIMATE 1 2547", valid)
    out = capsys.readouterr().out
    assert "1/30 VALIDATED" in out and "30/30" in out and "DONE" in out
    assert len(prompts) == 1 and len({slot for slot, _ in calls}) == len(calls) == 30
    assert all(b[1] - a[1] >= 62 for a, b in zip(calls, calls[1:]))
    with (folder / "observations.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 63 and sum(r["state"] == "VALIDATED" for r in rows) == 24
    assert sum(r["state"] == "REJECTED" for r in rows) == 6
    assert sum(r["quota_basis"] == "LOCAL_ESTIMATE" for r in rows) == 30
    raw = (folder / "model-candidates.jsonl").read_text().splitlines()
    assert len(raw) == 30 and "sample" in raw[0] and "mock-only" not in out
    assert "sample" not in (folder / "observations.csv").read_text()
    run("", valid)
    assert len(calls) == 30 and len(prompts) == 1


@pytest.mark.parametrize("line", ["", "SEND", "RUN FREE ESTIMATE 250 200", "RUN FREE ESTIMATE 1 105097",
                                  "RUN FREE EXACT 1 19903 1", "RUN PAID EXACT 1 20000 1"])
def test_refuse_without_budget_or_consent(batch, line):
    run, calls, _, _ = batch
    with pytest.raises(ValueError):
        run(line, valid)
    assert not calls


@pytest.mark.parametrize("failure", ["quota", "timeout", "usage", "unavailable", "network"])
def test_ambiguous_stops_without_retry(batch, failure):
    run, calls, _, folder = batch

    def failed(request):
        if failure == "unavailable":
            return httpx.Response(503)
        if failure == "network":
            raise httpx.ConnectError("mock")
        if failure == "quota":
            return httpx.Response(429)
        if failure == "timeout":
            raise httpx.ReadTimeout("mock")
        return answer("{}", None)

    with pytest.raises(SystemExit, match="Stopped"):
        run("RUN FREE ESTIMATE 1 2547", failed)
    assert "UNCERTAIN" in (folder / "observations.csv").read_text()
    with closing(sqlite3.connect(":memory:")) as memory:
        status = pilot.preflight(pilot.LEDGER, pilot.reader(memory), inspect=True)
    assert status["blocked"][0]["reason"] == {
        "unavailable": "PROVIDER_UNAVAILABLE", "network": "PROVIDER_NETWORK_ERROR",
        "quota": "PROVIDER_QUOTA", "timeout": "PROVIDER_TIMEOUT", "usage": "USAGE_UNCERTAIN",
    }[failure]
    with pytest.raises(ValueError, match="CHECK_RESERVATION"):
        run("RUN FREE ESTIMATE 1 2547", valid)
    assert len(calls) == 1


def test_interrupt_and_resume_skips_completed(batch, monkeypatch):
    run, calls, _, folder = batch
    advance = pilot_batch.sleep

    def interrupt(seconds):
        if calls:
            raise KeyboardInterrupt
        advance(seconds)

    monkeypatch.setattr(pilot_batch, "sleep", interrupt)
    with pytest.raises(KeyboardInterrupt):
        run("RUN FREE EXACT 1 20000 3", valid)
    assert "VALIDATED" in (folder / "observations.csv").read_text()
    monkeypatch.setattr(pilot_batch, "sleep", advance)
    run("RUN FREE EXACT 1 20000 2", valid)
    assert len(calls) == len(set(slot for slot, _ in calls)) == 3


def test_withheld_sensitive_candidate(batch):
    run, _, _, folder = batch
    run("RUN FREE EXACT 1 19904 1", lambda _: answer('{"text":"mock-only"}'))
    assert not (folder / "model-candidates.jsonl").read_text()
    assert "PRIVATE" in (folder / "observations.csv").read_text()


def test_interruption_in_flight_leaves_permanent_reservation(batch):
    run, calls, _, folder = batch

    def interrupt(request):
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        run("RUN FREE ESTIMATE 1 2547", interrupt)
    assert "RESERVED" in (folder / "observations.csv").read_text()
    with pytest.raises(ValueError, match="CHECK_RESERVATION"):
        run("RUN FREE ESTIMATE 1 2547", valid)
    assert len(calls) == 1


def test_batch_rejects_concurrent_writer(batch):
    import fcntl

    run, calls, prompts, _ = batch
    with pilot.LEDGER.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with pytest.raises(BlockingIOError):
            run("RUN FREE ESTIMATE 1 2547", valid)
    assert not calls and not prompts


@pytest.mark.parametrize("key,value", [("OSS_AI_PROVIDER", "openai"), ("OSS_AI_BUDGET_MICROS", "1"),
                                       ("OSS_AI_MODEL", "other"), ("GEMINI_API_KEY", "")])
def test_batch_checks_profile_before_consent(batch, monkeypatch, key, value):
    run, calls, prompts, _ = batch
    monkeypatch.setenv(key, value)
    with pytest.raises(ValueError, match="PROFILE"):
        run("RUN FREE ESTIMATE 1 2547", valid)
    assert not calls and not prompts


def test_cost_signal_stops_batch(batch, monkeypatch):
    from dataclasses import replace

    run, calls, _, folder = batch
    original = PilotGemini.explain
    monkeypatch.setattr(PilotGemini, "explain", lambda self, req: replace(
        original(self, req), actual_cost_micros=1))
    with pytest.raises(SystemExit, match="Stopped"):
        run("RUN FREE ESTIMATE 1 2547", valid)
    assert len(calls) == 1 and "USAGE_UNCERTAIN" in (folder / "observations.csv").read_text()


def test_invalid_json_recorded_without_publishing(batch):
    run, calls, _, folder = batch
    run("RUN FREE EXACT 1 19904 1", lambda _: answer("{"))
    assert len(calls) == 1
    assert "INVALID_JSON" in (folder / "observations.csv").read_text()
    assert not (folder / "model-candidates.jsonl").read_text()


def test_empty_claims_timeout_and_targeted_recovery(batch, monkeypatch, capsys):
    """Synthetic replay only. Never open the user's ledger."""
    run, calls, _, folder = batch
    labels = iter([("COMPATIBLE", "REVIEW"), ("INCOMPATIBLE", "DENY")])

    def respond(request):
        body = json.loads(request.content)
        assert body["generationConfig"]["maxOutputTokens"] == 4096
        if len(calls) == 3:
            raise httpx.ReadTimeout("mock")
        technical, policy = next(labels)
        return answer(json.dumps(dict(technical=technical, policy=policy, text="iddialar", claims=[])))

    with pytest.raises(SystemExit, match="Stopped"):
        run("RUN FREE ESTIMATE 1 2547", respond)
    with (folder / "observations.csv").open() as stream:
        data = [x for x in csv.DictReader(stream) if x["started"]]
    assert [(x["technical"], x["policy"]) for x in data[:2]] == [
        ("COMPATIBLE", "REVIEW"), ("INCOMPATIBLE", "DENY")]
    assert all(x["finish_reason"] == "STOP" and x["validation_detail"] == "EMPTY_CLAIMS"
               and x["candidate_schema"] == "False" and x["state"] == "REJECTED" for x in data[:2])
    assert data[2]["state"] == "UNCERTAIN" and data[2]["finish_reason"] == ""
    assert data[2]["error"] == "PROVIDER_TIMEOUT"
    before = pilot.LEDGER.read_bytes()
    capsys.readouterr()
    monkeypatch.setattr("sys.argv", ["pilot.py", "check"])
    with pytest.raises(SystemExit, match="Blocked"):
        pilot.main()
    report = json.loads(capsys.readouterr().out)
    assert report["waiting"] == 27 and report["reservations"] == 3
    assert report["blocked"] == [dict(slot="EV09-02-C-1", state="UNCERTAIN", reason="PROVIDER_TIMEOUT")]
    assert len(report["rejected"]) == 2 and "iddialar" not in str(report)
    assert before == pilot.LEDGER.read_bytes()
    with closing(sqlite3.connect(pilot.LEDGER)) as db:
        project, = db.execute("SELECT DISTINCT project FROM attempts").fetchone()
        with pytest.raises(ValueError, match="NOT_READY"):
            pilot.reconcile(db, project, "EV09-02-C-1")
        pilot_batch.sleep(60)
        pilot_batch.sleep(60)
        with pytest.raises(ValueError, match="NOT_READY"):
            pilot.reconcile(db, project, "EV09-01-B-1")
        pilot.reconcile(db, project, "EV09-02-C-1")
        row = json.loads(db.execute("SELECT result FROM attempts WHERE slot='EV09-02-C-1'").fetchone()[0])
        assert row["original_state"] == "UNCERTAIN" and row["state"] == "CLOSED_UNKNOWN"
        assert row["error"] == "PROVIDER_TIMEOUT" and row["sent"] is None
    monkeypatch.setattr("sys.argv", ["pilot.py", "auto"])
    run("RUN FREE EXACT 1 19904 1", valid)
    assert len(calls) == 4 and calls[-1][0] == "EV09-03-B-1"


def test_truncation_is_not_empty_claims(batch):
    run, calls, _, folder = batch

    def truncated(request):
        body = answer("{}").json()
        body["candidates"][0]["finishReason"] = "MAX_TOKENS"
        return httpx.Response(200, json=body)

    with pytest.raises(SystemExit, match="Stopped"):
        run("RUN FREE EXACT 1 19904 1", truncated)
    with (folder / "observations.csv").open() as stream:
        row, = [x for x in csv.DictReader(stream) if x["started"]]
    assert row["state"] == "UNCERTAIN" and row["finish_reason"] == "MAX_TOKENS"
    assert not row["candidate_schema"] and not row["validation_detail"]
    assert len(calls) == 1


def test_legacy_rejection_is_diagnosed_without_regrading():
    old = {"error": "LOCAL_VALIDATION", "candidate_schema": False,
           "model_candidate": '{"claims":[],"text":"iddialar"}'}
    before = old.copy()
    assert pilot.validation_detail(old) == "EMPTY_CLAIMS"
    assert old == before
