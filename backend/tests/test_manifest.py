from pathlib import Path

import pytest

from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import (
    DependencyKind,
    InputError,
    SourceKind,
    SpecKind,
    parse_manifest,
)
from app.settings import input_limits_from_env

FIXTURES = Path(__file__).parent / "fixtures"


def test_manifest_preserves_declarations_and_optional_precedence() -> None:
    manifest = parse_manifest((FIXTURES / "package.json").read_bytes())
    declarations = {(item.name, item.kind): item for item in manifest.declarations}
    assert manifest.name == "example-app"
    assert manifest.version == "1.0.0"
    assert manifest.license == "MIT"
    assert declarations["a", DependencyKind.RUNTIME].declared_spec == "^1.0.0"
    assert declarations["a", DependencyKind.RUNTIME].spec_kind == SpecKind.RANGE
    assert declarations["tool", DependencyKind.RUNTIME].shadowed
    assert not declarations["tool", DependencyKind.OPTIONAL].shadowed
    assert declarations["tool", DependencyKind.OPTIONAL].spec_kind == SpecKind.EXACT
    assert declarations["tagged", DependencyKind.DEV].spec_kind == SpecKind.TAG
    assert declarations["@example/peer", DependencyKind.PEER].optional_peer


def test_missing_optional_fields_are_not_licenses_or_dependencies() -> None:
    result = parse_manifest(b"{}")
    assert result.name is None and result.version is None and result.license is None
    assert result.declarations == ()


@pytest.mark.parametrize(
    ("data", "code"),
    [
        (b'{"name":"\xff"}', "INVALID_UTF8"),
        (b"[{}]", "JSON_OBJECT_REQUIRED"),
        (b'{"dependencies": {', "INVALID_JSON"),
        (b'{"x":NaN}', "INVALID_JSON"),
        (b'{"dependencies":{"a":"1.0.0","a":"2.0.0"}}', "DUPLICATE_KEY"),
        (b'{"version":1}', "INVALID_FIELD_TYPE"),
        (b'{"version":"1.x"}', "INVALID_ROOT_VERSION"),
        (b'{"dependencies":null}', "INVALID_DEPENDENCY_MAP"),
        (b'{"dependencies":{"a":1}}', "INVALID_DEPENDENCY_SPEC"),
        (b'{"dependencies":{"../a":"1.0.0"}}', "INVALID_PACKAGE_NAME"),
        (b'{"peerDependenciesMeta":{"a":{"optional":"yes"}}}', "INVALID_PEER_METADATA"),
    ],
)
def test_rejects_invalid_content(data: bytes, code: str) -> None:
    with pytest.raises(InputError, match=code):
        parse_manifest(data)


def test_size_and_depth_apply_before_parsing() -> None:
    assert parse_manifest(b"{}", InputLimits(max_bytes=2)).declarations == ()
    with pytest.raises(InputError, match="FILE_TOO_LARGE"):
        parse_manifest(b" {} ", InputLimits(max_bytes=2))
    with pytest.raises(InputError, match="JSON_DEPTH_LIMIT"):
        parse_manifest(b'{"dependencies":{}}', InputLimits(max_depth=1))
    assert parse_manifest(
        b'{"description":"{[ and \\\" quoted"}', InputLimits(max_depth=1)
    ).declarations == ()


def test_environment_limit_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OSS_MAX_JSON_BYTES", "128")
    monkeypatch.setenv("OSS_MAX_JSON_DEPTH", "5")
    assert input_limits_from_env() == InputLimits(max_bytes=128, max_depth=5)
    monkeypatch.setenv("OSS_MAX_JSON_DEPTH", "1000")
    with pytest.raises(ValueError):
        input_limits_from_env()


def test_redacts_non_registry_reference_content() -> None:
    manifest = parse_manifest(
        b'{"dependencies":{"local":"file:../local","git":"git+ssh://git@internal.invalid/p","ws":"workspace:*"}}'
    )
    assert [item.source_kind for item in manifest.declarations] == [
        SourceKind.LOCAL_PATH, SourceKind.GIT, SourceKind.WORKSPACE
    ]
    assert all(item.declared_spec is None for item in manifest.declarations)


def test_safe_but_invalid_range_is_kept_as_unverified_declaration() -> None:
    result = parse_manifest(b'{"dependencies":{"a":">=1.0.0 invalid"}}')
    item, = result.declarations
    assert item.declared_spec == ">=1.0.0 invalid"
    assert item.spec_kind == SpecKind.UNKNOWN
