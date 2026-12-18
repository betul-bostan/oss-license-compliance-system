import json
import os
import sqlite3
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from time import time

import httpx
import pytest

from pilot import (GEMINI_MODEL, PilotGemini, authorize, init, inputs, observations,
                   plan, prepare, reader, reconcile, reserve, send_one, slot_of)
from pilot_report import export


@pytest.fixture
def lab():
    with closing(sqlite3.connect(":memory:")) as db, closing(sqlite3.connect(":memory:")) as memory:
        init(db)
        yield db, reader(memory)


@pytest.mark.parametrize("gate", ["PILOT_ENABLED", "PILOT_EXECUTION_APPROVED", "PILOT_EXPLORATORY",
                                 "PILOT_PROJECT_EXCLUSIVE", "PILOT_PROJECT", "OSS_GEMINI_FREE_VERIFIED",
                                 "OSS_GEMINI_QUOTA_VERIFIED", "PILOT_REMAINING_RPM", "PILOT_REMAINING_TPM",
                                 "PILOT_REMAINING_RPD", "GEMINI_API_KEY"])
def test_live_gates_are_mandatory(monkeypatch, gate):
    for key in ("PILOT_ENABLED", "PILOT_EXECUTION_APPROVED", "PILOT_EXPLORATORY",
                "PILOT_PROJECT_EXCLUSIVE", "OSS_GEMINI_FREE_VERIFIED", "OSS_GEMINI_QUOTA_VERIFIED",
                "PILOT_REMAINING_RPM", "PILOT_REMAINING_RPD"):
        monkeypatch.setenv(key, "1")
    for key, value in {"PILOT_PROJECT":"lab", "PILOT_REMAINING_TPM":"19904", "GEMINI_API_KEY":"offline",
                       "OSS_AI_MODEL":GEMINI_MODEL, "OSS_AI_PROVIDER":"gemini", "OSS_AI_BUDGET_MICROS":"0"}.items():
        monkeypatch.setenv(key, value)
    assert authorize(os.environ)[1] == 1
    monkeypatch.delenv(gate)
    with pytest.raises((ValueError, RuntimeError)):
        authorize(os.environ)


def test_fixed_slots_and_privacy(lab):
    db, kb = lab
    cases = list(plan(kb))
    assert len({slot_of(c) for c in cases}) == 63
    assert sum(c["state"] == "WAITING" for c in cases) == 30
    assert sum(c["state"] == "SIMULATED_TIMEOUT" for c in cases) == 6
    for case in cases:
        if case["state"] != "WAITING":
            continue
        req, context = prepare(inputs()[case["id"]], kb, case["arm"])
        obj = json.loads(req.data)
        assert ("sources" in obj) == (case["arm"] == "C")
        assert not any(word in req.data for word in ("EV09-", "EVAL-", "REDACT-ME", "SRC-", "GOV-RULE"))
        if case["arm"] == "B":
            assert not {"policyCounts", "technicalCounts", "choices"} & obj.keys()
        payload = PilotGemini("offline")._payload(req)
        assert len(json.dumps(payload, ensure_ascii=False).encode()) + 1024 + req.output_tokens <= 24000
        assert payload["generationConfig"]["temperature"] == 0


def test_rate_project_budget_and_atomic_limit(lab):
    db, _ = lab
    start = 1800000000
    with pytest.raises(ValueError):
        reserve(db, "first", "one", 50, 19905, start)
    for i in range(30):
        now = start + 61*i
        reserve(db, str(i), "one", 50, 19904, now)
        with db:
            db.execute("UPDATE attempts SET ended=? WHERE slot=?", (now, str(i)))
        for slot, project, stamp in [(str(i), "one", now+60), ("new", "two", now+60), ("new", "one", now+59)]:
            with pytest.raises(ValueError):
                reserve(db, slot, project, 50, 1000, stamp)
    with pytest.raises(ValueError, match="LIMIT"):
        reserve(db, "extra", "one", 50, 1000, start + 30*61)


def test_two_process_connections_share_one_reservation(tmp_path):
    path = tmp_path / "race.sqlite"
    with closing(sqlite3.connect(path)) as db:
        init(db)

    def claim(i):
        with closing(sqlite3.connect(path)) as conn:
            try:
                reserve(conn, str(i), "lab", 5, 1000, time())
                return True
            except ValueError:
                return False

    with ThreadPoolExecutor(2) as workers:
        assert sum(workers.map(claim, [1, 2])) == 1


@pytest.mark.parametrize("failure", [429, 503, "timeout"])
def test_failed_attempt_remains_counted_and_cannot_be_replayed(lab, failure, monkeypatch):
    clock = [1800000000]
    monkeypatch.setattr("pilot.time", lambda: clock[0])
    db, kb = lab
    calls = []

    def failed(req):
        calls.append(req)
        if failure == "timeout":
            raise httpx.ReadTimeout("offline")
        return httpx.Response(failure)

    provider = PilotGemini("offline", transport=httpx.MockTransport(failed))
    assert send_one(db, kb, provider, "lab", 1) == "UNCERTAIN"
    clock[0] += 180
    with pytest.raises(ValueError, match="RECONCILE_FIRST"):
        send_one(db, kb, provider, "lab", 1)
    reconcile(db, "lab")
    with pytest.raises(ValueError, match="LOCKED"):
        send_one(db, kb, provider, "lab", 10)
    clock[0] += 61
    with pytest.raises(ValueError, match="LIMIT"):
        send_one(db, kb, provider, "lab", 10)
    assert len(calls) == 1
    assert db.execute("SELECT count(*) FROM attempts").fetchone()[0] == 1


def test_offline_full_run_and_blinding(lab, tmp_path, monkeypatch):
    db, kb = lab
    clock = [1800000000]
    monkeypatch.setattr("pilot.time", lambda: clock[0])

    def respond(req):
        payload = json.loads(req.content)
        data = json.loads(payload["contents"][0]["parts"][0]["text"])
        if "sources" in data:
            claims = [{"text": s["choices"][0], "sectionIds": [s["sectionId"]]} for s in data["sources"]]
            candidate = {"claims": claims, "text": "\n".join(c["text"] for c in claims)}
        else:
            candidate = {"technical": "UNKNOWN", "policy": "REVIEW", "abstain": False, "text": "Test",
                         "claims": [{"text": "Test", "sectionIds": ["MIT|unversioned-v3.29.0|permission-notice"]}]}
        return httpx.Response(200, json={"modelVersion": GEMINI_MODEL,
            "usageMetadata": {"promptTokenCount": 650, "candidatesTokenCount": 55},
            "candidates": [{"finishReason": "STOP", "content": {"role": "model",
                "parts": [{"text": json.dumps(candidate)}]}}]})

    provider = PilotGemini("offline", transport=httpx.MockTransport(respond))
    for _ in range(30):
        assert send_one(db, kb, provider, "lab", 42) in ("VALIDATED", "REJECTED")
        clock[0] += 61
    assert send_one(db, kb, provider, "lab", 42) == "DONE"
    records = list(observations(db, kb))
    assert sum(x["state"] == "VALIDATED" for x in records) == 24
    assert all(x["state"] == "REJECTED" for x in records if x["id"] == "EV09-04" and x["arm"] != "A")
    export(records, tmp_path)
    blind, = tmp_path.glob("*/blind-review.csv")
    assert "EV09-" not in blind.read_text() and "arm" not in blind.read_text().splitlines()[0]


def test_abandoned_slot_is_closed_not_requeued(lab, monkeypatch):
    db, kb = lab
    clock = [1800000000]
    monkeypatch.setattr("pilot.time", lambda: clock[0])
    reserve(db, "EV09-01-B-1", "lab", 5, 1500, clock[0])
    with pytest.raises(ValueError):
        reconcile(db, "lab")
    clock[0] += 180
    with pytest.raises(ValueError):
        reserve(db, "EV09-02-B-1", "lab", 5, 1500, clock[0])
    reconcile(db, "lab")
    state = {slot_of(x): x["state"] for x in observations(db, kb)}
    assert state["EV09-01-B-1"] == "CLOSED_UNKNOWN"
    assert state["EV09-02-B-1"] == "WAITING"
    with pytest.raises(ValueError):
        reserve(db, "EV09-01-B-1", "lab", 5, 1500, clock[0]+61)


def test_missing_usage_does_not_publish_or_refund(lab):
    db, kb = lab
    def response(req):
        return httpx.Response(200, json={"modelVersion": GEMINI_MODEL, "candidates": [
            {"finishReason": "STOP", "content": {"role": "model", "parts": [{"text": "{}"}]}}]})
    provider = PilotGemini("offline", transport=httpx.MockTransport(response))
    assert send_one(db, kb, provider, "lab", 5) == "UNCERTAIN"
    rec, = [r for r in observations(db, kb) if r["state"] == "UNCERTAIN"]
    assert rec["sent"] and rec["error"] == "USAGE_UNCERTAIN" and "payload" not in rec


def test_default_offline_refuses_without_approval():
    with pytest.raises(ValueError, match="NOT_APPROVED"):
        authorize({})


def test_read_only_preflight_does_not_reset_or_send(lab, tmp_path, monkeypatch):
    from pilot import preflight

    monkeypatch.setattr(PilotGemini, "explain", lambda *_: pytest.fail("network"))
    _, kb = lab
    path = tmp_path / "pilot.sqlite3"
    with pytest.raises(sqlite3.OperationalError):
        preflight(path, kb)
    assert not path.exists()
    with closing(sqlite3.connect(path)) as db:
        init(db)
        before = path.read_bytes()
        assert preflight(path, kb) == {"integrity": "ok", "reservations": 0, "waiting": 30,
                                       "limit": 30, "quota": "NOT_CHECKED", "live_authorized": False}
        assert path.read_bytes() == before
        reserve(db, "EV09-01-B-1", "lab", 1, 3000, time() - 180)
        with pytest.raises(ValueError, match="CHECK_RESERVATION"):
            preflight(path, kb)
        reconcile(db, "lab")
        assert preflight(path, kb)["waiting"] == 29


def test_missing_counter_cannot_be_recreated_by_cli(tmp_path, monkeypatch):
    import pilot

    path = tmp_path / "missing.sqlite3"
    monkeypatch.setattr(pilot, "LEDGER", path)
    monkeypatch.setattr(pilot, "LEGACY", set())
    monkeypatch.setattr(pilot, "authorize", lambda _: ("lab", 1))
    monkeypatch.setattr("sys.argv", ["pilot.py", "next"])
    with pytest.raises(sqlite3.OperationalError):
        pilot.main()
    assert not path.exists()


@pytest.mark.parametrize("answers", [
    [""], ["FREE", ""], ["FREE", "1 19903 1"], ["FREE", "0 250000 500"],
    ["FREE", "1 250000 0"], ["FREE", "16 250000 1"], ["FREE", "1 250001 1"],
    ["FREE", "1 250000 501"], ["FREE", "1 19904 1", "NO"],
])
def test_unconfirmed_snapshot_blocks_even_with_stale_flags(monkeypatch, answers):
    import pilot

    for key in ("OSS_GEMINI_FREE_VERIFIED", "PILOT_REFERENCES_REVIEWED", "OSS_GEMINI_QUOTA_VERIFIED"):
        monkeypatch.setenv(key, "1")
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    with pytest.raises(ValueError):
        pilot.confirm("SEND")


def test_quota_dry_run_does_not_authorize_or_charge(tmp_path, monkeypatch, capsys):
    import pilot

    path = tmp_path / "dry.sqlite3"
    with closing(sqlite3.connect(path)) as db:
        init(db)
    initial = path.read_bytes()
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr(pilot, "LEDGER", path)
    monkeypatch.setattr(pilot, "LEGACY", set())
    monkeypatch.setattr("sys.argv", ["pilot.py", "quota"])
    replies = iter(["FREE", "1 19904 7"])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    pilot.main()
    state = json.loads(capsys.readouterr().out)
    assert state["daily_upper_bound"] == 7 and not state["live_authorized"]
    assert initial == path.read_bytes()


def test_stale_confirmation_stops(monkeypatch):
    import pilot

    clock = iter([0, 60])
    replies = iter(["FREE", "1 19904 1", "SEND"])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    monkeypatch.setattr(pilot, "monotonic", lambda: next(clock))
    with pytest.raises(ValueError, match="CANCELLED"):
        pilot.confirm("SEND")


def test_source_screen_is_case_specific_and_does_not_grant_acceptance(lab, tmp_path):
    import csv
    from pilot_report import in_scope

    cite = dict(spdxId="GPL-3.0-only", documentVersion="3.0", sectionKey="6",
                officialUrl="https://opensource.org/license/gpl-3.0")
    assert in_scope("EV09-03", cite)
    assert not in_scope("EV09-04", cite)
    assert not in_scope("EV09-03", dict(cite, officialUrl="https://example.org"))
    assert not in_scope("EV09-03", dict(cite, documentVersion="2.0"))
    _, kb = lab
    rows = list(plan(kb))
    row = next(x for x in rows if x["arm"] == "B" and x["id"] == "EV09-03")
    cite["sectionId"] = "00000000-0000-4000-8000-000000000001"
    claim = {"text": "Unverified", "citations": [cite]}
    row.update(schema=True, state="VALIDATED", payload={"text": claim["text"], "claims": [claim, claim]})
    export(rows, tmp_path)
    with (tmp_path / "metrics-exploratory-v3.csv").open() as f:
        metrics = {r["metric"]: r for r in csv.DictReader(f) if r["arm"] == "B"}
    assert metrics["citation_in_scope"]["numerator"] == "2"
    assert metrics["claim_with_scoped_citation"]["denominator"] == "1"
    assert metrics["citation_accuracy"]["percent"] == metrics["groundedness"]["percent"] == ""


def test_exploratory_version_preserves_labels_and_amends_facts():
    import csv
    from pilot import REFERENCE_PIN
    from pilot_arms import DOCS, facts, frozen

    with (DOCS / "evaluation-reference-v1.csv").open() as f:
        old = list(csv.DictReader(f))
    current = frozen("reference", REFERENCE_PIN)
    assert len(old) == len(current) == 7
    for row in old:
        for key in ("technical", "policy"):
            assert row[key] == current[row["id"]][key]
    rows = inputs()
    for case in ("EV09-01", "EV09-07"):
        assert facts(rows[case])["original_grant_available"] is False
    for case in ("EV09-04", "EV09-06"):
        assert facts(rows[case])["distribution_form"] == "SOURCE" and facts(rows[case])["modified"]
    assert facts(rows["EV09-03"])["upstream_relevant_notice"]
    assert facts(rows["EV09-05"])["copied_kernel_code"] is False


def test_exploratory_cli_one_mock_dispatch_without_human_approval(tmp_path, monkeypatch, capsys):
    import pilot

    path = tmp_path / "mock.sqlite3"
    with closing(sqlite3.connect(path)) as db:
        init(db)
    monkeypatch.setattr(pilot, "LEDGER", path)
    monkeypatch.setattr(pilot, "LEGACY", set())
    monkeypatch.setattr("sys.argv", ["pilot.py", "next"])
    monkeypatch.setattr(pilot.os, "environ", dict(os.environ))
    monkeypatch.setattr("app.infrastructure.provider_configuration.environ", pilot.os.environ)
    monkeypatch.delenv("PILOT_REFERENCES_REVIEWED", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "offline")
    monkeypatch.setenv("OSS_AI_PROVIDER", "gemini")
    monkeypatch.setenv("OSS_AI_MODEL", GEMINI_MODEL)
    monkeypatch.setenv("OSS_AI_BUDGET_MICROS", "0")
    calls = []

    def respond(request):
        calls.append(request.url.host)
        return httpx.Response(429)

    monkeypatch.setattr(pilot, "PilotGemini", lambda key: PilotGemini(key, transport=httpx.MockTransport(respond)))
    replies = iter(["FREE", "1 19904 1", "SEND"])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    pilot.main()
    assert capsys.readouterr().out.strip() == "UNCERTAIN"
    assert "PILOT_REFERENCES_REVIEWED" not in os.environ
    with pytest.raises(ValueError, match="CHECK_RESERVATION"):
        pilot.main()
    assert calls == ["generativelanguage.googleapis.com"]
    with closing(sqlite3.connect(path)) as db:
        assert db.execute("SELECT count(*) FROM attempts").fetchone()[0] == 1
