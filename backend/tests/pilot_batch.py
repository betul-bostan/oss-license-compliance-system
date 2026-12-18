"""Operator-attested, bounded batches for the isolated exploratory pilot only."""
from dataclasses import dataclass
import os
from time import monotonic, sleep, time

from app.infrastructure.gemini_provider import GEMINI_MODEL


@dataclass(frozen=True)
class Budget:
    basis: str
    daily: int
    snapshot: tuple[int, ...]


def authorize_batch(reserved):
    if (os.getenv("OSS_AI_PROVIDER") != "gemini" or os.getenv("OSS_AI_MODEL") != GEMINI_MODEL
            or os.getenv("OSS_AI_BUDGET_MICROS") != "0" or not os.getenv("GEMINI_API_KEY", "").strip()
            or os.getenv("OSS_AI_CONTEXT_LIMIT", "24000") != "24000"
            or os.getenv("OSS_AI_OUTPUT_TOKENS", "4096") != "4096"):
        raise ValueError("PROFILE")
    started = monotonic()
    print(f"Exploratory v3 | OSS License Compliance | {GEMINI_MODEL} | up to {30-reserved} calls")
    print("Confirm matching key, current Free Tier, 15 RPM / 250000 TPM / 500 RPD, "
          "exclusive use and fresh complete usage. Unknown or paid: press Enter to stop.")
    parts = input("RUN FREE EXACT <remaining RPM TPM RPD> or RUN FREE ESTIMATE "
                  "<28-day requests input_tokens>: ").split()
    if (monotonic() - started >= 60 or parts[:2] != ["RUN", "FREE"] or len(parts) < 5
            or not all(x.isascii() and x.isdecimal() for x in parts[3:])):
        raise ValueError("CANCELLED")
    return parse_budget(reserved, parts[2], parts[3:])


def confirm_closure(slot, reserved):
    started = monotonic()
    print(f"Only close {slot} after the previous process stopped. Count it as spent. "
          "Verify OSS License Compliance, Gemini 3.5 Flash-Lite, current Free Tier, unchanged limits, "
          "exclusive use, complete fresh totals and zero charges. If uncertain press Enter.")
    parts = input(f"CLOSE {slot} FREE ZERO_COST ESTIMATE <28-day requests input_tokens> "
                  "or replace ESTIMATE with EXACT <remaining RPM TPM RPD>: ").split()
    if (monotonic() - started >= 60 or parts[:4] != ["CLOSE", slot, "FREE", "ZERO_COST"]
            or len(parts) < 7 or not all(x.isascii() and x.isdecimal() for x in parts[5:])):
        raise ValueError("CANCELLED")
    return parse_budget(reserved, parts[4], parts[5:])


def parse_budget(reserved, basis, numbers):
    values = tuple(map(int, numbers))
    if basis == "EXACT" and len(values) == 3:
        rpm, tpm, daily = values
        if 1 <= rpm <= 15 and 19904 <= tpm <= 250000 and 1 <= daily <= 500:
            return Budget("USER_REPORTED", daily, values)
    if basis == "ESTIMATE" and len(values) == 2:
        requests, tokens = values
        # Count the whole period against today and keep half the limits unused.
        # Charge local reservations again in case the usage panel lags.
        daily = 250 - requests - reserved
        if daily > 0 and requests >= 1 and 0 < tokens and 125000 - tokens >= 19904:
            return Budget("LOCAL_ESTIMATE", daily, values)
    raise ValueError("QUOTA")


def run_batch(db, reserved, budget, dispatch):
    count = min(30 - reserved, budget.daily)
    print(f"{budget.basis} | up to {count} new reservations | Ctrl+C to stop", flush=True)
    start = monotonic()
    wall = time()
    for offset in range(count):
        # An idle minute also clears the previous user's minute window at startup.
        sleep(60)
        elapsed = monotonic() - start
        if elapsed >= 3600 or abs(time() - wall - elapsed) > 5:
            raise ValueError("STALE_SESSION")
        n = reserved + offset
        if db.execute("SELECT count(*) FROM attempts").fetchone()[0] != n:
            raise ValueError("LEDGER_CHANGED")
        print(f"{n+1}/30 ...", flush=True)
        state = dispatch(budget.daily - offset)
        print(f"{n+1}/30 {state}", flush=True)
        if state not in ("VALIDATED", "REJECTED", "ABSTAINED"):
            return state
    return "DONE" if reserved + count == 30 else "BUDGET_STOP"
