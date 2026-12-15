"""OpenAI Responses adapter. An HTTP failure never contains provider response text."""

from time import monotonic

import httpx

from app.application.llm_port import INSTRUCTIONS, OUTPUT_SCHEMA, ExplanationRequest, ProviderAnswer, ProviderError
from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import InputError, read_json_object

RESPONSES_URL = "https://api.openai.com/v1/responses"
LUNA_MODEL = "gpt-6-luna"
MAX_RESPONSE_BYTES = 256 * 1024


def _usage_amount(usage: dict, field: str) -> int | None:
    amount = usage.get(field)
    return amount if type(amount) is int and 0 <= amount <= 2**31 - 1 else None


class OpenAIProvider:
    provider_id = "openai"

    def __init__(self, api_key: str, model: str = LUNA_MODEL, *, timeout: float = 20,
                 transport: httpx.BaseTransport | None = None) -> None:
        self._api_key = api_key
        self.model_id = model
        self._timeout = timeout
        self._transport = transport

    def explain(self, request: ExplanationRequest) -> ProviderAnswer:
        if not self._api_key.strip():
            raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE", not_sent=True)
        payload = {
            "model": self.model_id, "instructions": INSTRUCTIONS, "input": request.data,
            "max_output_tokens": request.output_tokens, "store": False, "service_tier": "default",
            "reasoning": {"effort": "none"},
            "text": {"format": {"type": "json_schema", "name": "license_explanation", "strict": True,
                                "schema": OUTPUT_SCHEMA}},
        }
        deadline = monotonic() + self._timeout
        try:
            with httpx.Client(
                timeout=self._timeout, transport=self._transport, trust_env=False, follow_redirects=False,
            ) as client:
                with client.stream("POST", RESPONSES_URL, json=payload,
                                   headers={"Authorization": f"Bearer {self._api_key}", "Accept-Encoding": "identity"}) as response:
                    if response.status_code in (401, 403, 404):
                        raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE")
                    if response.status_code == 429:
                        raise ProviderError("PROVIDER_QUOTA")
                    if response.status_code != 200:
                        raise ProviderError("PROVIDER_UNAVAILABLE")
                    if response.headers.get("content-encoding", "identity").lower() != "identity":
                        raise ProviderError("PROVIDER_INVALID_RESPONSE", rejected=True)
                    body = bytearray()
                    for chunk in response.iter_bytes():
                        if monotonic() > deadline:
                            raise ProviderError("PROVIDER_TIMEOUT")
                        if len(body) + len(chunk) > MAX_RESPONSE_BYTES:
                            raise ProviderError("PROVIDER_INVALID_RESPONSE", rejected=True)
                        body.extend(chunk)
        except httpx.TimeoutException:
            raise ProviderError("PROVIDER_TIMEOUT") from None
        except httpx.HTTPError:
            raise ProviderError("PROVIDER_NETWORK_ERROR") from None
        try:
            result = read_json_object(bytes(body), InputLimits(max_bytes=MAX_RESPONSE_BYTES))
            if result.get("status") != "completed" or result.get("model") != self.model_id:
                raise ValueError
            messages = [item for item in result["output"] if item["type"] != "reasoning"]
            message, = messages
            if message["type"] != "message" or message["role"] != "assistant":
                raise ValueError
            item, = message["content"]
            if item["type"] != "output_text" or not isinstance(item["text"], str):
                raise ValueError
        except (KeyError, TypeError, InputError, ValueError):
            raise ProviderError("PROVIDER_INVALID_RESPONSE", rejected=True) from None
        usage = result.get("usage")
        if not isinstance(usage, dict):
            usage = {}
        # Token counts do not prove the charged price, including cache and tariff adjustments.
        return ProviderAnswer(item["text"], _usage_amount(usage, "input_tokens"), _usage_amount(usage, "output_tokens"))
