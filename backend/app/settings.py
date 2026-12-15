from os import environ

from app.domain.input_limits import InputLimits


def input_limits_from_env() -> InputLimits:
    defaults = InputLimits()
    return InputLimits(
        max_bytes=int(environ.get("OSS_MAX_JSON_BYTES", defaults.max_bytes)),
        max_depth=int(environ.get("OSS_MAX_JSON_DEPTH", defaults.max_depth)),
    )
