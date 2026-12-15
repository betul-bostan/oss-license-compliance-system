"""Strict npm version and range predicates. Never resolve a version or contact a registry."""

import nodesemver
import re

# node-semver enforces these limits for version strings and numeric components.
MAX_VERSION_LENGTH = 256
MAX_SAFE_INTEGER = 2**53 - 1
NUMERIC = re.compile(r"[0-9]+")
RANGE_SYNTAX = re.compile(r"[0-9A-Za-z.*+<>=~^| \t-]+\Z", re.ASCII)
VERSION = re.compile(
    r"v?(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?\Z",
    re.ASCII,
)


def exact_version(value: str) -> bool:
    if len(value) > MAX_VERSION_LENGTH:
        return False
    match = VERSION.fullmatch(value.strip())
    if match is None or any(int(part) > MAX_SAFE_INTEGER for part in match.groups()[:3]):
        return False
    return all(
        not NUMERIC.fullmatch(part) or part == "0" or not part.startswith("0")
        for part in (match[4] or "").split(".")
    )


def npm_range(spec: str) -> bool:
    if len(spec) > MAX_VERSION_LENGTH or (spec and not RANGE_SYNTAX.fullmatch(spec)):
        return False
    try:
        return nodesemver.valid_range(spec, False) is not None
    except (TypeError, ValueError, IndexError, OverflowError):
        return False


def satisfies(version: str, spec: str) -> bool | None:
    """Return None when static comparison cannot be made."""
    if not exact_version(version) or not npm_range(spec):
        return None
    try:
        return nodesemver.satisfies(version.strip(), spec, False)
    except (TypeError, ValueError, IndexError, OverflowError):
        return None
