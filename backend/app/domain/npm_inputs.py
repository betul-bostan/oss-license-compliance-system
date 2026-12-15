"""Safe JSON and declaration parsing shared by npm manifests and lockfiles."""

from dataclasses import dataclass
from enum import StrEnum
import json
import re
from typing import Any
from unicodedata import category

from app.domain.input_limits import InputLimits
from app.domain.npm_semver import exact_version, npm_range


class InputError(ValueError):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


class DependencyKind(StrEnum):
    RUNTIME = "RUNTIME"
    DEV = "DEV"
    OPTIONAL = "OPTIONAL"
    PEER = "PEER"


class SourceKind(StrEnum):
    PUBLIC_NPM = "PUBLIC_NPM"
    PRIVATE_REGISTRY = "PRIVATE_REGISTRY"
    GIT = "GIT"
    LOCAL_PATH = "LOCAL_PATH"
    WORKSPACE = "WORKSPACE"
    OTHER_UNSUPPORTED = "OTHER_UNSUPPORTED"
    UNKNOWN = "UNKNOWN"


class SpecKind(StrEnum):
    EXACT = "EXACT"
    RANGE = "RANGE"
    TAG = "TAG"
    UNSUPPORTED = "UNSUPPORTED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class Declaration:
    name: str
    kind: DependencyKind
    declared_spec: str | None
    spec_kind: SpecKind
    source_kind: SourceKind = SourceKind.UNKNOWN
    shadowed: bool = False
    optional_peer: bool = False


@dataclass(frozen=True, slots=True)
class Manifest:
    name: str | None
    version: str | None
    license: str | None
    declarations: tuple[Declaration, ...]


DEPENDENCY_FIELDS = (
    ("dependencies", DependencyKind.RUNTIME),
    ("devDependencies", DependencyKind.DEV),
    ("optionalDependencies", DependencyKind.OPTIONAL),
    ("peerDependencies", DependencyKind.PEER),
)
NAME = re.compile(r"(?:@[A-Za-z0-9][A-Za-z0-9._~-]*/)?[A-Za-z0-9][A-Za-z0-9._~-]*\Z")
TAG = re.compile(r"[A-Za-z][A-Za-z0-9._-]*\Z")
SAFE_VERSION_LIKE = re.compile(r"[<>=~^ \t]*v?[0-9][0-9A-Za-z.*+<>=~^| \t-]*\Z")
GIT_PREFIXES = ("git:", "git+", "git@", "github:", "gitlab:", "bitbucket:", "ssh:")
LOCAL_PREFIXES = ("file:", "link:", "./", "../", "/", "~/")
VERSION_TEXT_LIMIT = 1024


def package_name(name: str) -> bool:
    return len(name) <= 214 and NAME.fullmatch(name) is not None


def _pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    for key, value in pairs:
        if key in obj:
            raise InputError("DUPLICATE_KEY")
        obj[key] = value
    return obj


def _constant(_value: str) -> None:
    raise InputError("INVALID_JSON")


def _check_depth(text: str, limit: int) -> None:
    depth = 0
    quoted = False
    escaped = False
    for char in text:
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char in "{[":
            depth += 1
            if depth > limit:
                raise InputError("JSON_DEPTH_LIMIT")
        elif char in "}]":
            depth -= 1
            if depth < 0:
                raise InputError("INVALID_JSON")


def read_json_object(data: bytes, limits: InputLimits) -> dict[str, Any]:
    if len(data) > limits.max_bytes:
        raise InputError("FILE_TOO_LARGE")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise InputError("INVALID_UTF8") from error
    _check_depth(text, limits.max_depth)
    try:
        obj = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    except InputError:
        raise
    except (ValueError, RecursionError) as error:
        raise InputError("INVALID_JSON") from error
    if not isinstance(obj, dict):
        raise InputError("JSON_OBJECT_REQUIRED")
    return obj


def _safe_text(value: str, max_length: int) -> bool:
    return len(value) <= max_length and all(
        not category(char).startswith("C") or char == "\t" for char in value
    )


def optional_text(obj: dict[str, Any], key: str) -> str | None:
    if key not in obj:
        return None
    value = obj[key]
    if not isinstance(value, str) or not _safe_text(value, VERSION_TEXT_LIMIT):
        raise InputError("INVALID_FIELD_TYPE")
    return value


def dependency_map(obj: dict[str, Any], field: str) -> dict[str, str]:
    values = obj.get(field, {})
    if not isinstance(values, dict):
        raise InputError("INVALID_DEPENDENCY_MAP")
    for name, spec in values.items():
        if not package_name(name):
            raise InputError("INVALID_PACKAGE_NAME")
        if not isinstance(spec, str) or not _safe_text(spec, VERSION_TEXT_LIMIT):
            raise InputError("INVALID_DEPENDENCY_SPEC")
    return values


def _optional_peers(obj: dict[str, Any]) -> set[str]:
    metadata = obj.get("peerDependenciesMeta", {})
    if not isinstance(metadata, dict):
        raise InputError("INVALID_PEER_METADATA")
    names = set()
    for name, attributes in metadata.items():
        if not package_name(name) or not isinstance(attributes, dict):
            raise InputError("INVALID_PEER_METADATA")
        optional = attributes.get("optional", False)
        if type(optional) is not bool:
            raise InputError("INVALID_PEER_METADATA")
        if optional:
            names.add(name)
    return names


def classify_spec(spec: str) -> tuple[SpecKind, SourceKind, str | None]:
    value = spec.strip()
    lower = value.lower()
    if lower.startswith("workspace:"):
        return SpecKind.UNSUPPORTED, SourceKind.WORKSPACE, None
    if lower.startswith(LOCAL_PREFIXES):
        return SpecKind.UNSUPPORTED, SourceKind.LOCAL_PATH, None
    if lower.startswith(GIT_PREFIXES) or re.fullmatch(r"[\w.-]+/[\w.-]+(?:#[^\s]+)?", value):
        return SpecKind.UNSUPPORTED, SourceKind.GIT, None
    if lower.startswith("npm:"):
        return SpecKind.UNSUPPORTED, SourceKind.OTHER_UNSUPPORTED, None
    if lower.startswith(("https:", "http:")):
        source = SourceKind.GIT if lower.partition("?")[0].endswith(".git") else SourceKind.OTHER_UNSUPPORTED
        return SpecKind.UNSUPPORTED, source, None
    if exact_version(value):
        return SpecKind.EXACT, SourceKind.UNKNOWN, spec
    if npm_range(value):
        return SpecKind.RANGE, SourceKind.UNKNOWN, spec
    if TAG.fullmatch(value):
        return SpecKind.TAG, SourceKind.UNKNOWN, spec
    safe_spec = spec if SAFE_VERSION_LIKE.fullmatch(value) else None
    return SpecKind.UNKNOWN, SourceKind.UNKNOWN, safe_spec


def read_declarations(obj: dict[str, Any]) -> tuple[Declaration, ...]:
    by_kind = {kind: dependency_map(obj, field) for field, kind in DEPENDENCY_FIELDS}
    optional_peers = _optional_peers(obj)
    optional = by_kind[DependencyKind.OPTIONAL]
    declarations = []
    for kind, dependencies in by_kind.items():
        for name, spec in dependencies.items():
            spec_kind, source_kind, safe_spec = classify_spec(spec)
            declarations.append(
                Declaration(
                    name, kind, safe_spec, spec_kind, source_kind,
                    shadowed=kind == DependencyKind.RUNTIME and name in optional,
                    optional_peer=kind == DependencyKind.PEER and name in optional_peers,
                )
            )
    return tuple(declarations)


def read_manifest_fields(root: dict[str, Any]) -> Manifest:
    name, version = optional_text(root, "name"), optional_text(root, "version")
    if name is not None and not package_name(name):
        raise InputError("INVALID_PACKAGE_NAME")
    if version is not None and not exact_version(version):
        raise InputError("INVALID_ROOT_VERSION")
    return Manifest(name, version, optional_text(root, "license"), read_declarations(root))


def parse_manifest(data: bytes, limits: InputLimits = InputLimits()) -> Manifest:
    return read_manifest_fields(read_json_object(data, limits))
