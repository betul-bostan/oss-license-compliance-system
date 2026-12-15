"""Read one exact version from the public npm Registry."""

from dataclasses import dataclass
from os import environ
from time import monotonic
from urllib.parse import quote

import httpx

from app.application.registry_enrichment import RegistryResult
from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import InputError, package_name, read_json_object
from app.domain.npm_semver import exact_version

REGISTRY = "https://registry.npmjs.org"


@dataclass(frozen=True, slots=True)
class RegistryLimits:
    timeout_seconds: float = 5.0
    max_response_bytes: int = 256 * 1024

    def __post_init__(self) -> None:
        if not 0 < self.timeout_seconds <= 60:
            raise ValueError("Registry timeout must be positive and at most 60 seconds")
        if not 0 < self.max_response_bytes <= 4 * 1024 * 1024:
            raise ValueError("Registry response limit must be positive and at most 4 MiB")


def registry_limits_from_env() -> RegistryLimits:
    defaults = RegistryLimits()
    return RegistryLimits(
        timeout_seconds=float(environ.get("OSS_REGISTRY_TIMEOUT_SECONDS", defaults.timeout_seconds)),
        max_response_bytes=int(environ.get("OSS_MAX_REGISTRY_RESPONSE_BYTES", defaults.max_response_bytes)),
    )


class NpmRegistryClient:
    def __init__(
        self, limits: RegistryLimits | None = None, *, transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.limits = limits or registry_limits_from_env()
        self._client = httpx.Client(
            timeout=self.limits.timeout_seconds, transport=transport, follow_redirects=False,
            trust_env=False, headers={"Accept": "application/json", "Accept-Encoding": "identity"},
        )

    def __enter__(self) -> "NpmRegistryClient":
        return self

    def __exit__(self, *_exc: object) -> None:
        self._client.close()

    def read_version(self, name: str, version: str) -> RegistryResult:
        if not package_name(name) or not exact_version(version) or version.strip() != version:
            return RegistryResult("INELIGIBLE")
        url = f"{REGISTRY}/{quote(name, safe='@')}/{quote(version, safe='')}"
        deadline = monotonic() + self.limits.timeout_seconds
        try:
            with self._client.stream("GET", url) as response:
                if response.status_code == 404:
                    return RegistryResult("NOT_FOUND", reason_code="REGISTRY_VERSION_NOT_FOUND")
                if response.status_code != 200:
                    return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_HTTP_ERROR")
                if response.headers.get("content-encoding", "identity").lower() != "identity":
                    return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_UNSUPPORTED_ENCODING")
                body = bytearray()
                for chunk in response.iter_bytes():
                    if monotonic() > deadline:
                        return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_TIMEOUT")
                    if len(body) + len(chunk) > self.limits.max_response_bytes:
                        return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_RESPONSE_TOO_LARGE")
                    body.extend(chunk)
        except httpx.TimeoutException:
            return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_TIMEOUT")
        except httpx.HTTPError:
            return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_NETWORK_ERROR")
        try:
            data = read_json_object(bytes(body), InputLimits(max_bytes=self.limits.max_response_bytes))
        except InputError:
            return RegistryResult("UNAVAILABLE", reason_code="REGISTRY_INVALID_JSON")
        if data.get("name") != name or data.get("version") != version:
            return RegistryResult("RESPONSE_MISMATCH", reason_code="REGISTRY_IDENTITY_MISMATCH")
        declaration = data.get("license")
        if not isinstance(declaration, str) or not declaration.strip():
            return RegistryResult("NO_LICENSE", url, reason_code="REGISTRY_LICENSE_MISSING")
        return RegistryResult("FOUND", url, declaration)
