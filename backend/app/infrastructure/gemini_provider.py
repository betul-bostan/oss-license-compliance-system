"""One Gemini Developer API request, without tools, redirects or automatic retries."""

from time import monotonic
from typing import Literal

import httpx
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from app.application.llm_port import INSTRUCTIONS, OUTPUT_SCHEMA, ExplanationRequest, ProviderAnswer, ProviderError
from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import InputError, read_json_object

GEMINI_MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
MAX_BYTES = 256 * 1024


class Part(BaseModel):
    text: str = Field(min_length=1)
    thought: bool = False


class Content(BaseModel):
    role: Literal["model"]
    parts: list[Part] = Field(min_length=1)


class Completion(BaseModel):
    finishReason: Literal["STOP"]
    content: Content


class Usage(BaseModel):
    promptTokenCount: int | None = Field(default=None, ge=0, le=2**31 - 1)
    candidatesTokenCount: int | None = Field(default=None, ge=0, le=2**31 - 1)


class Envelope(BaseModel):
    model_config = ConfigDict(strict=True)
    candidates: list[Completion] = Field(min_length=1, max_length=1)
    modelVersion: str = Field(pattern=r"^gemini-3\.5-flash-lite(-[0-9]+)*$", max_length=96)
    usageMetadata: Usage = Field(default_factory=Usage)


class GeminiProvider:
    provider_id = "gemini"
    model_id = GEMINI_MODEL

    def __init__(self, key: str, *, timeout: float = 20, transport: httpx.BaseTransport | None = None):
        self._key = key
        self._timeout = timeout
        self._transport = transport

    def _payload(self, request: ExplanationRequest) -> dict:
        return {
            "systemInstruction": {"parts": [{"text": INSTRUCTIONS}]},
            "contents": [{"role": "user", "parts": [{"text": request.data}]}],
            "generationConfig": {
                "maxOutputTokens": request.output_tokens,
                "responseFormat": {"text": {"mimeType": "APPLICATION_JSON", "schema": OUTPUT_SCHEMA}},
            },
        }

    def _validate_envelope(self, data: dict) -> Envelope:
        return Envelope.model_validate(data, strict=True)

    def explain(self, request: ExplanationRequest) -> ProviderAnswer:
        if not self._key or not all(33 <= ord(char) <= 126 for char in self._key):
            raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE", not_sent=True)
        payload = self._payload(request)
        deadline = monotonic() + self._timeout
        try:
            with httpx.Client(transport=self._transport, timeout=self._timeout, trust_env=False,
                              follow_redirects=False) as client:
                with client.stream("POST", URL, json=payload,
                                   headers={"x-goog-api-key": self._key, "Accept-Encoding": "identity"}) as result:
                    if result.status_code == 429:
                        raise ProviderError("PROVIDER_QUOTA")
                    if result.status_code in (400, 401, 403, 404):
                        raise ProviderError("PROVIDER_ACCESS_UNAVAILABLE")
                    if result.status_code != 200:
                        raise ProviderError("PROVIDER_UNAVAILABLE")
                    if result.headers.get("content-encoding", "identity").lower() != "identity":
                        raise ValueError
                    raw = bytearray()
                    for block in result.iter_bytes():
                        if monotonic() > deadline:
                            raise ProviderError("PROVIDER_TIMEOUT")
                        if len(raw) + len(block) > MAX_BYTES:
                            raise ValueError
                        raw.extend(block)
            data = read_json_object(bytes(raw), InputLimits(max_bytes=MAX_BYTES))
            envelope = self._validate_envelope(data)
            answer, = [p.text for p in envelope.candidates[0].content.parts if not p.thought]
        except httpx.TimeoutException:
            raise ProviderError("PROVIDER_TIMEOUT") from None
        except httpx.HTTPError:
            raise ProviderError("PROVIDER_NETWORK_ERROR") from None
        except (InputError, ValidationError, ValueError):
            raise ProviderError("PROVIDER_INVALID_RESPONSE", rejected=True) from None
        usage = envelope.usageMetadata
        return ProviderAnswer(answer, usage.promptTokenCount, usage.candidatesTokenCount,
                              model_revision=envelope.modelVersion)
