import json
from pathlib import Path

import pytest

from app.domain.npm_semver import satisfies

CASES = json.loads((Path(__file__).parent / "fixtures" / "npm-semver-cases.json").read_bytes())


@pytest.mark.parametrize(("version", "spec", "expected"), CASES)
def test_matches_npm_range_semantics(version: str, spec: str, expected: bool | None) -> None:
    assert satisfies(version, spec) is expected


@pytest.mark.parametrize("version,spec", [
    ("1.2.3+" + "a" * 251, "*"),
    ("1.2.3", " " * 256 + "*"),
    ("1.2.3", "workspace:*"),
    ("9007199254740992.0.0", "*"),
])
def test_unverifiable_range_or_version_never_confirms_an_edge(version, spec):
    assert satisfies(version, spec) is None


@pytest.mark.parametrize("operation", ["valid_range", "satisfies"])
def test_semver_library_failure_is_not_a_version_mismatch(monkeypatch, operation):
    def fail(*args):
        raise ValueError("synthetic parser failure")

    monkeypatch.setattr(f"app.domain.npm_semver.nodesemver.{operation}", fail)
    assert satisfies("1.2.3", "^1.2.0") is None
