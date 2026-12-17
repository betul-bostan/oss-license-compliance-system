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

    return run, calls, prompts, tmp_path / "pilot-export"


def answer(text, tokens=400):
    return httpx.Response(200, json={"modelVersion": pilot.GEMINI_MODEL,
        "usageMetadata": {"promptTokenCount": tokens, "candidatesTokenCount": 35},
        "candidates": [{"finishReason": "STOP", "content": {"role": "model", "parts": [{"text": text}]}}]})


def valid(request):
    data = json.loads(json.loads(request.content)["contents"][0]["parts"][0]["text"])
    if "sources" in data:
        claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in data["sources"]]
        return answer(json.dumps({"text": "\n".join(c["text"] for c in claims), "claims": claims}))
    return answer(json.dumps({"technical": "UNKNOWN", "policy": "REVIEW", "text": "sample",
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


@pytest.mark.parametrize("failure", ["quota", "timeout", "usage"])
def test_ambiguous_stops_without_retry(batch, failure):
    run, calls, _, folder = batch

    def failed(request):
        if failure == "quota":
            return httpx.Response(429)
        if failure == "timeout":
            raise httpx.ReadTimeout("mock")
        return answer("{}", None)

    with pytest.raises(SystemExit, match="Stopped"):
        run("RUN FREE ESTIMATE 1 2547", failed)
    assert "UNCERTAIN" in (folder / "observations.csv").read_text()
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
