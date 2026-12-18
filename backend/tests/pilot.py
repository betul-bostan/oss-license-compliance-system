"""Single-step and bounded academic pilot. No scheduled jobs, retries or production database access."""
import argparse
import fcntl
from contextlib import ExitStack, closing
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import sqlite3
from time import monotonic, perf_counter, time
from zoneinfo import ZoneInfo

from app.application.llm_port import ExplanationRequest, ProviderError
from app.application.rag_context import ExplanationGate
from app.domain.spdx_normalization import SENSITIVE
from app.infrastructure.gemini_provider import GEMINI_MODEL
from app.infrastructure.provider_configuration import gemini_profile
from test_explanations import MockProvider
from pilot_batch import Budget, authorize_batch, confirm_closure, run_batch
from pilot_arms import PILOT_TIMEOUT, PilotGemini, decide, evaluate, frozen, inputs, prepare, reader, unique

REFERENCE_PIN = "c3b7aa9eb624ca0670d7792bdac52b8a23afaefbf8b04ab666066061e78ace7f"
LEDGER = Path(__file__).resolve().parents[1] / ".data/academic-v1.sqlite3"
SETTINGS = {"model": GEMINI_MODEL, "temperature": 0, "output_limit": 4096, "protocol": "exploratory-v3",
            "timeout_seconds": PILOT_TIMEOUT}
PROJECT = sha256(b"OSS License Compliance").hexdigest()
LEGACY = {"EV09-01-B-1", "EV09-02-B-1", "EV09-02-C-1"}



def plan(kb):
    frozen("reference", REFERENCE_PIN)
    rows = inputs()
    for repeat, order in enumerate(("ABC", "BCA", "CAB"), 1):
        for key, row in rows.items():
            for arm in order:
                rec = dict(id=key, arm=arm, repeat=repeat, state="WAITING", sent=False, protocol=SETTINGS["protocol"])
                if arm != "B":
                    start = perf_counter()
                    result = decide(row, kb)
                    rec.update(technical=result.technical.status, policy=result.policy.status,
                               rule_ms=round((perf_counter() - start) * 1000, 3))
                    if arm == "A":
                        rec["state"] = "RULE"
                    elif not result.technical.source_section_ids:
                        rec["state"] = "NO_SOURCE"
                if arm != "A" and row["perturbation"] == "provider timeout":
                    try:
                        MockProvider("outage").explain(ExplanationRequest("{}", 4096))
                    except ProviderError as error:
                        if error.code != "PROVIDER_TIMEOUT":
                            raise
                        rec["state"] = "SIMULATED_TIMEOUT"
                    else:
                        raise ValueError("EXPECTED_TIMEOUT")
                if rec["state"] != "WAITING":
                    rec["protocol"] = "offline"
                yield rec


def quota_snapshot():
    """Fresh operator attestations, never inferred from project ceilings or cached environment."""
    if input("OSS License Compliance / gemini-3.5-flash-lite: verified Free Tier, matching key "
             "and exclusive project use now [FREE]: ") != "FREE":
        raise ValueError("UNVERIFIED")
    numbers = input("Verified remaining RPM TPM RPD (not limits or peaks; blank stops): ").split()
    if len(numbers) != 3 or not all(x.isascii() and x.isdecimal() for x in numbers):
        raise ValueError("QUOTA")
    rpm, tpm, rpd = map(int, numbers)
    validate_quota(rpm, tpm, rpd)
    return rpm, tpm, rpd


def validate_quota(rpm, tpm, rpd):
    if not (1 <= rpm <= 15 and 19904 <= tpm <= 250000 and 1 <= rpd <= 500):
        raise ValueError("QUOTA")


def authorize(env):
    if any(env.get(k) != "1" for k in ("PILOT_ENABLED", "PILOT_EXECUTION_APPROVED",
                                      "PILOT_EXPLORATORY", "PILOT_PROJECT_EXCLUSIVE")):
        raise ValueError("NOT_APPROVED")
    profile = gemini_profile()
    if not env.get("PILOT_PROJECT") or profile.output_tokens != 4096 or profile.context_limit != 24000:
        raise ValueError("PROFILE")
    rpm, tpm, rpd = [int(env.get("PILOT_REMAINING_" + k, "0")) for k in ("RPM", "TPM", "RPD")]
    validate_quota(rpm, tpm, rpd)
    return sha256(env["PILOT_PROJECT"].encode()).hexdigest(), rpd


def confirm(action):
    start = monotonic()
    rpm, tpm, rpd = quota_snapshot()
    if input(f"Exploratory v3, one action only [{action}]: ") != action or monotonic() - start >= 60:
        raise ValueError("CANCELLED")
    # Only this subprocess, after explicit current confirmation. No reviewer attestation.
    os.environ.update(
        PILOT_PROJECT="OSS License Compliance", PILOT_PROJECT_EXCLUSIVE="1",
        PILOT_ENABLED="1", PILOT_EXECUTION_APPROVED="1", PILOT_EXPLORATORY="1",
        OSS_GEMINI_FREE_VERIFIED="1", OSS_GEMINI_QUOTA_VERIFIED="1",
        PILOT_REMAINING_RPM=str(rpm), PILOT_REMAINING_TPM=str(tpm), PILOT_REMAINING_RPD=str(rpd),
    )
    return authorize(os.environ)


def init(db):
    db.execute("CREATE TABLE IF NOT EXISTS attempts(slot TEXT PRIMARY KEY, project TEXT NOT NULL, "
               "started REAL NOT NULL, ended REAL, result TEXT NOT NULL)")


def reserve(db, slot, project, rpd, upper, now, budget: Budget | None = None):
    if not 0 < upper <= 19904:
        raise ValueError("CONTEXT")
    day = datetime.fromtimestamp(now, ZoneInfo("America/Los_Angeles")).replace(
        hour=0, minute=0, second=0, microsecond=0).timestamp()
    with db:
        db.execute("BEGIN IMMEDIATE")
        rows = db.execute("SELECT slot,project,started,ended,result FROM attempts").fetchall()
        if any(p != project or end is None or now - end < 60 or s == slot for s, p, _, end, _ in rows):
            raise ValueError("LOCKED")
        if any(json.loads(r)["state"] == "UNCERTAIN" for *_, r in rows):
            raise ValueError("RECONCILE_FIRST")
        today = [json.loads(r) for _, _, start, _, r in rows if start >= day]
        cap = min([rpd + len(today)] + [r["daily_cap"] for r in today])
        if len(rows) >= 30 or len(today) >= cap:
            raise ValueError("LIMIT")
        record = dict(SETTINGS, started=now, daily_cap=cap, state="RESERVED", input_bound=upper, sent=None)
        if budget:
            record.update(quota_basis=budget.basis, quota_snapshot=budget.snapshot, mode="auto")
        db.execute("INSERT INTO attempts VALUES (?,?,?,NULL,?)", (slot, project, now, json.dumps(record)))
        return record


def slot_of(item):
    return f"{item['id']}-{item['arm']}-{item['repeat']}"


def observations(db, kb):
    results = {slot: json.loads(data) for slot, data in db.execute("SELECT slot,result FROM attempts")}
    for item in plan(kb):
        item.update(results.get(slot_of(item), {}))
        yield item


def send_one(db, kb, provider, project, rpd, budget=None):
    items = list(observations(db, kb))
    item = next((x for x in items if x["state"] == "WAITING"), None)
    if not item:
        return "DONE"
    row = inputs()[item["id"]]
    req, context = prepare(row, kb, item["arm"])
    upper = len(json.dumps(provider._payload(req), ensure_ascii=False).encode()) + 1024
    slot = slot_of(item)
    record = reserve(db, slot, project, rpd, upper, time(), budget)
    provider.finish_reason = None
    start = perf_counter()
    try:
        answer = provider.explain(req)
        record["model_ms"] = round((perf_counter() - start) * 1000, 3)
        record.update(sent=True, revision=answer.model_revision, input_tokens=answer.input_tokens,
                      output_tokens=answer.output_tokens)
        # Capture the candidate before any test perturbation, never the HTTP envelope.
        try:
            decoded = json.dumps(json.loads(answer.candidate, object_pairs_hook=unique), ensure_ascii=False)
            private = (provider.contains_secret(answer.candidate)
                       or any(SENSITIVE.search(x.replace(chr(34), "")) or "REDACT-ME" in x for x in (answer.candidate, decoded)))
            if not private:
                record["model_candidate"] = answer.candidate
            else:
                record["error"] = "PRIVATE"
        except (ValueError, RecursionError):
            record["error"] = "INVALID_JSON"
        if (answer.actual_cost_micros not in (0, None) or answer.input_tokens is None or
                answer.output_tokens is None or not 0 < answer.input_tokens <= 19904
                or not 0 < answer.output_tokens <= 4096
                or not answer.model_revision):
            raise ProviderError("USAGE_UNCERTAIN")
        previous = {entry["revision"] for entry in items if entry.get("revision")}
        if previous and previous != {answer.model_revision}:
            raise ProviderError("REVISION_CHANGED")
        record["state"] = "REJECTED"
        try:
            if "model_candidate" not in record:
                raise ValueError("WITHHELD")
            evaluate(answer.candidate, context, row, kb, record)
            record["state"] = "ABSTAINED" if record.get("validation_detail") == "ABSTAINED" else "VALIDATED"
        except (KeyError, TypeError, ValueError, IndexError, ExplanationGate, RuntimeError, RecursionError):
            record.setdefault("error", "LOCAL_VALIDATION")
    except ProviderError as exc:
        record.update(state="UNCERTAIN", sent=False if exc.not_sent else record["sent"], error=exc.code)
    finally:
        record["finish_reason"] = provider.finish_reason
        record["elapsed_ms"] = round((perf_counter() - start) * 1000, 3)
    with db:
        updated = db.execute("UPDATE attempts SET result=?,ended=? WHERE slot=? AND ended IS NULL",
                             (json.dumps(record), time(), slot))
        if updated.rowcount != 1:
            raise ValueError("LATE_RESPONSE")
    return record["state"]


def reconcile(db, project, expected_slot=None, budget=None):
    # Count an interrupted reservation permanently. Never dispatch it again.
    with db:
        db.execute("BEGIN IMMEDIATE")
        rows = db.execute("SELECT slot,result,started,ended,project FROM attempts WHERE "
                          "json_extract(result,'$.state') IN ('UNCERTAIN','RESERVED')").fetchall()
        if len(rows) != 1:
            raise ValueError("NOT_READY")
        row = rows[0]
        if (row[4] != project or (expected_slot is not None and row[0] != expected_slot)
                or time() - max(row[2], row[3] or row[2]) < 120):
            raise ValueError("NOT_READY")
        record = json.loads(row[1])
        if budget is not None:
            guard_estimate(db, budget)
            record.update(closure_basis=budget.basis, closure_snapshot=budget.snapshot,
                          charged_reservation=True, closed_at=time())
        record.update(original_state=record["state"], original_ended=row[3], state="CLOSED_UNKNOWN")
        db.execute("UPDATE attempts SET ended=?,result=? WHERE slot=?", (time(), json.dumps(record), row[0]))


def validation_detail(record):
    # Derive a safe diagnostic for older rows without mutating the evidence.
    if record.get("error") == "LOCAL_VALIDATION" and record.get("model_candidate"):
        obj = json.loads(record["model_candidate"])
        if isinstance(obj, dict) and obj.get("claims") == []:
            return "EMPTY_CLAIMS"
    return record.get("validation_detail")


def preflight(path, kb, *, inspect=False, legacy=frozenset()):
    # Do not create a replacement counter or access credentials during inspection.
    if path.is_symlink():
        raise ValueError("LEDGER_LINK")
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        db.execute("BEGIN")
        if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise ValueError("INTEGRITY")
        rows = db.execute("SELECT slot,project,ended,result FROM attempts").fetchall()
    eligible = {slot_of(x) for x in plan(kb) if x["state"] == "WAITING"}
    if (len(eligible) != 30 or len({project for _, project, _, _ in rows}) > 1
            or len({slot for slot, *_ in rows}) != len(rows)):
        raise ValueError("LEDGER_MISMATCH")
    if legacy and (not legacy.issubset({r[0] for r in rows}) or any(r[1] != PROJECT for r in rows)):
        raise ValueError("MISSING_HISTORY")
    blocked, rejected = [], []
    for slot, _, end, result in rows:
        rec = json.loads(result)
        expected = "exploratory-v2" if slot in legacy else SETTINGS["protocol"]
        if rec.get("protocol") != expected or slot not in eligible:
            raise ValueError("PROTOCOL_MISMATCH")
        state = rec.get("state")
        if state in ("RESERVED", "UNCERTAIN"):
            # Only expose known diagnostic codes, never arbitrary ledger content.
            reason = rec.get("error")
            if reason not in ("PROVIDER_TIMEOUT", "PROVIDER_UNAVAILABLE", "PROVIDER_QUOTA",
                              "PROVIDER_NETWORK_ERROR", "PROVIDER_ACCESS_UNAVAILABLE",
                              "PROVIDER_INVALID_RESPONSE", "USAGE_UNCERTAIN"):
                reason = "CHECK_RESERVATION"
            blocked.append({"slot": slot, "state": state, "reason": reason})
        elif end is None or state not in ("VALIDATED", "REJECTED", "ABSTAINED", "CLOSED_UNKNOWN"):
            raise ValueError("CHECK_RESERVATION")
        if state == "REJECTED":
            rejected.append({"slot": slot, "reason": validation_detail(rec) or "REJECTED"})
    if blocked and not inspect:
        raise ValueError("CHECK_RESERVATION")
    report = {"integrity": "ok", "reservations": len(rows), "waiting": len(eligible) - len(rows),
              "limit": 30, "quota": "NOT_CHECKED", "live_authorized": False}
    if inspect:
        report.update(blocked=blocked, rejected=rejected)
    return report


def guard_estimate(db, budget):
    if budget.basis != "LOCAL_ESTIMATE":
        return
    requests, tokens = budget.snapshot
    recent = [json.loads(r) for r, in db.execute(
        "SELECT result FROM attempts WHERE started >= ?", (time() - 28 * 86400,))]
    known = [r for r in recent if r.get("sent") is True]
    if requests < len(known) or tokens < sum(r.get("input_tokens") or 0 for r in known):
        raise ValueError("STALE_USAGE")
    # Also reserve a full input window for each unresolved or written-off attempt.
    unknown = sum(r["state"] in ("RESERVED", "UNCERTAIN", "CLOSED_UNKNOWN") for r in recent)
    if 125000 - tokens - unknown * 19904 < 19904:
        raise ValueError("TOKEN_HEADROOM")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("auto", "quota", "check", "offline", "next", "export", "reconcile"))
    mode = parser.parse_args().command
    os.umask(0o077)
    if mode in ("check", "quota"):
        with closing(sqlite3.connect(":memory:")) as memory:
            state = preflight(LEDGER, reader(memory), inspect=mode == "check", legacy=LEGACY)
            if mode == "quota":
                _, _, rpd = quota_snapshot()
                state.update(quota="USER_REPORTED", daily_upper_bound=min(rpd, state["waiting"]))
            print(json.dumps(state))
            if state.get("blocked"):
                raise SystemExit("Blocked. Verify project usage and cost. Never retry a reserved slot.")
        return
    LEDGER.parent.mkdir(exist_ok=True)
    if LEDGER.is_symlink():
        raise ValueError("LEDGER_LINK")
    # The existing ledger must survive across sessions. Never recreate a lost counter.
    target = ":memory:" if mode == "offline" else LEDGER.as_uri() + "?mode=rw"
    with closing(sqlite3.connect(target, uri=True)) as db, closing(sqlite3.connect(":memory:")) as memory, ExitStack() as stack:
        if mode in ("auto", "next", "reconcile"):
            lock = stack.enter_context(LEDGER.with_suffix(".lock").open("a"))
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        kb = reader(memory)
        if mode == "auto":
            from pilot_report import export
            status = preflight(LEDGER, kb, legacy=LEGACY)
            if not status["waiting"]:
                export(list(observations(db, kb)), LEDGER.parent / "pilot-export-v3")
                print("DONE")
                return
            project = PROJECT
            budget = authorize_batch(status["reservations"])
            guard_estimate(db, budget)
            provider = PilotGemini(os.environ["GEMINI_API_KEY"].strip())
            def dispatch(left):
                return send_one(db, kb, provider, project, left, budget)

            try:
                result = run_batch(db, status["reservations"], budget, dispatch)
            finally:
                export(list(observations(db, kb)), LEDGER.parent / "pilot-export-v3")
            print(result)
            if result == "UNCERTAIN":
                raise SystemExit("Stopped. Inspect the local ledger and quota before reconciliation.")
        elif mode == "reconcile":
            print("Stop the old process. Do not close if billing or the usage snapshot is uncertain.")
            blocked = preflight(LEDGER, kb, inspect=True, legacy=LEGACY)["blocked"]
            if len(blocked) != 1:
                raise ValueError("NOT_READY")
            slot = blocked[0]["slot"]
            reserved = db.execute("SELECT count(*) FROM attempts").fetchone()[0]
            budget = confirm_closure(slot, reserved)
            reconcile(db, PROJECT, slot, budget)
            print(slot, "CLOSED_UNKNOWN")
        elif mode == "next":
            if not preflight(LEDGER, kb, legacy=LEGACY)["waiting"]:
                print("DONE")
                return
            last = db.execute("SELECT max(ended) FROM attempts").fetchone()[0]
            if last is not None and time() - last < 60:
                raise ValueError("LOCKED")
            project, rpd = confirm("SEND")
            provider = PilotGemini(os.environ["GEMINI_API_KEY"].strip())
            print(send_one(db, kb, provider, project, rpd))
        else:
            from pilot_report import export
            items = list(plan(kb) if mode == "offline" else observations(db, kb))
            export(items, LEDGER.parent / ("pilot-" + mode + "-v3"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        raise SystemExit("Stopped. Run check before resuming. Never reset reservations.") from None
    except (ValueError, ProviderError, sqlite3.Error, OSError, EOFError, ExplanationGate):
        raise SystemExit("Stopped. Check approvals, limits and ledger. Do not retry the same slot.") from None
