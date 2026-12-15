"""Live configuration is disabled unless the server records the approval gates."""

from datetime import datetime
from os import environ

from app.application.explanation_profile import ExplanationProfile
from app.application.llm_port import ProviderError
from app.infrastructure.openai_provider import LUNA_MODEL, OpenAIProvider

# Conservative Standard short-context floors, including the 12-hour cache-write rate.
MIN_INPUT_RATE_MICROS = 250000
MIN_OUTPUT_RATE_MICROS = 500000


def live_profile() -> ExplanationProfile:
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
