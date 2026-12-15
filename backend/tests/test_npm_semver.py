import json
from pathlib import Path

import pytest

from app.domain.npm_semver import satisfies

CASES = json.loads((Path(__file__).parent / "fixtures" / "npm-semver-cases.json").read_bytes())


@pytest.mark.parametrize(("version", "spec", "expected"), CASES)
def test_matches_npm_range_semantics(version: str, spec: str, expected: bool | None) -> None:
    assert satisfies(version, spec) is expected
