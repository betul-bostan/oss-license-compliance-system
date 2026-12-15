from os import environ

from app.domain.input_limits import InputLimits
from app.domain.spdx_parser import SpdxLimits


def input_limits_from_env() -> InputLimits:
    defaults = InputLimits()
    return InputLimits(
        max_bytes=int(environ.get("OSS_MAX_JSON_BYTES", defaults.max_bytes)),
        max_depth=int(environ.get("OSS_MAX_JSON_DEPTH", defaults.max_depth)),
    )


def registry_request_limit_from_env() -> int:
    limit = int(environ.get("OSS_MAX_REGISTRY_REQUESTS", 24))
    if not 0 <= limit <= 256:
        raise ValueError("Registry request limit must be between 0 and 256")
    return limit

def spdx_limits_from_env() -> SpdxLimits:
    defaults = SpdxLimits()
    return SpdxLimits(
        max_length=int(environ.get("OSS_MAX_SPDX_LENGTH", defaults.max_length)),
        max_tokens=int(environ.get("OSS_MAX_SPDX_TOKENS", defaults.max_tokens)),
        max_depth=int(environ.get("OSS_MAX_SPDX_DEPTH", defaults.max_depth)),
    )
