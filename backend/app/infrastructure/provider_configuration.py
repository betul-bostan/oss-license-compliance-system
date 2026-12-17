"""Live configuration is disabled unless the server records the approval gates."""

from datetime import UTC, datetime, timedelta
from os import environ

from app.application.explanation_profile import ExplanationProfile
from app.application.llm_port import ProviderError
from app.infrastructure.gemini_provider import GEMINI_MODEL, GeminiProvider
from app.infrastructure.openai_provider import LUNA_MODEL, OpenAIProvider

# Conservative Standard short-context floors, including the 12-hour cache-write rate.
MIN_INPUT_RATE_MICROS = 250000
MIN_OUTPUT_RATE_MICROS = 500000


def gemini_profile() -> ExplanationProfile:
    if environ.get("OSS_AI_PROVIDER") != "gemini":
        raise ProviderError("PROVIDER_NOT_ENABLED", not_sent=True)
    # Project billing and available quota must be confirmed in AI Studio outside this process.
    if any(environ.get(name) != "1" for name in ("OSS_GEMINI_FREE_VERIFIED", "OSS_GEMINI_QUOTA_VERIFIED")):
        raise ProviderError("PROVIDER_APPROVAL_REQUIRED", not_sent=True)
    key = environ.get("GEMINI_API_KEY", "").strip()
    if not key or environ.get("OSS_AI_MODEL", GEMINI_MODEL) != GEMINI_MODEL:
        raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE", not_sent=True)
    now = datetime.now(UTC)
    try:
        timeout = float(environ.get("OSS_AI_TIMEOUT_SECONDS", "20"))
        if not 0 < timeout <= 60 or environ.get("OSS_AI_BUDGET_MICROS") not in (None, "", "0"):
            raise ValueError
        return ExplanationProfile(
            provider=GeminiProvider(key, timeout=timeout), currency="USD", budget_micros=0,
            tariff_ref="gemini-free-only", input_rate_micros=0, output_rate_micros=0,
            period_start=now - timedelta(days=1), period_end=now + timedelta(minutes=5),
            request_limit=1, context_limit=min(24000, int(environ.get("OSS_AI_CONTEXT_LIMIT", "24000"))),
            output_tokens=min(4096, int(environ.get("OSS_AI_OUTPUT_TOKENS", "4096"))),
        )
    except (ValueError, OverflowError):
        raise ProviderError("PROVIDER_BUDGET_UNVERIFIED", not_sent=True) from None


def live_profile() -> ExplanationProfile:
    if environ.get("OSS_AI_PROVIDER") == "gemini":
        return gemini_profile()
    if environ.get("OSS_AI_PROVIDER") != "openai":
        raise ProviderError("PROVIDER_NOT_ENABLED", not_sent=True)
    if not all(environ.get(key) == "1" for key in (
        "OSS_AI_ACCESS_VERIFIED", "OSS_AI_MODEL_VERIFIED", "OSS_AI_COST_VERIFIED",
    )):
        raise ProviderError("PROVIDER_APPROVAL_REQUIRED", not_sent=True)
    key = environ.get("OPENAI_API_KEY", "").strip()
    model = environ.get("OSS_AI_MODEL", LUNA_MODEL)
    if not key or model != LUNA_MODEL:
        raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE", not_sent=True)
    try:
        timeout = float(environ.get("OSS_AI_TIMEOUT_SECONDS", "20"))
        input_rate = int(environ["OSS_AI_INPUT_MAX_RATE_MICROS"])
        output_rate = int(environ["OSS_AI_OUTPUT_MAX_RATE_MICROS"])
        if not 0 < timeout <= 60 or input_rate < MIN_INPUT_RATE_MICROS or output_rate < MIN_OUTPUT_RATE_MICROS:
            raise ValueError
        return ExplanationProfile(
            provider=OpenAIProvider(key, model, timeout=timeout),
            budget_micros=int(environ["OSS_AI_BUDGET_MICROS"]), currency="USD",
            tariff_ref=environ["OSS_AI_TARIFF_REF"],
            period_start=datetime.fromisoformat(environ["OSS_AI_PERIOD_START"]),
            period_end=datetime.fromisoformat(environ["OSS_AI_PERIOD_END"]),
            input_rate_micros=input_rate,
            output_rate_micros=output_rate,
            context_limit=int(environ.get("OSS_AI_CONTEXT_LIMIT", "24000")),
            output_tokens=int(environ.get("OSS_AI_OUTPUT_TOKENS", "4096")),
        )
    except (KeyError, ValueError, OverflowError):
        raise ProviderError("PROVIDER_BUDGET_UNVERIFIED", not_sent=True) from None
