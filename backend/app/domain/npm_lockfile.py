"""Parse the root and installed locations from npm lockfile versions 2 and 3."""

from dataclasses import dataclass
from typing import Any
from urllib.parse import unquote, urlsplit

from app.domain.input_limits import InputLimits
from app.domain.npm_inputs import (
    Declaration,
    InputError,
    Manifest,
    SourceKind,
    classify_spec,
    optional_text,
    package_name,
    read_declarations,
    read_json_object,
    read_manifest_fields,
)
from app.domain.npm_semver import exact_version


@dataclass(frozen=True, slots=True)
class LockedPackage:
    name: str
    location: str
    hierarchy: tuple[str, ...]
    resolved_version: str | None
    source_kind: SourceKind
    flags: tuple[str, ...]
    declarations: tuple[Declaration, ...]
    license: str | None

    @property
    def node_key(self) -> str:
        return f"lock:{self.location}"


@dataclass(frozen=True, slots=True)
class LockIssue:
    code: str
    location: str | None = None


@dataclass(frozen=True, slots=True)
class Lockfile:
    version: int
    root: Manifest
    packages: tuple[LockedPackage, ...]
    issues: tuple[LockIssue, ...]


def installation_hierarchy(location: str) -> tuple[str, ...]:
    if not location or len(location) > 2048:
        raise InputError("INVALID_PACKAGE_LOCATION")
    parts = location.split("/")
    if len(parts) > 192:
        raise InputError("INVALID_PACKAGE_LOCATION")
    names = []
    index = 0
    while index < len(parts):
        if parts[index] != "node_modules" or index + 1 >= len(parts):
            raise InputError("INVALID_PACKAGE_LOCATION")
        index += 1
        name = parts[index]
        index += 1
        if name.startswith("@") and index < len(parts):
            name += "/" + parts[index]
            index += 1
        if not package_name(name):
            raise InputError("INVALID_PACKAGE_LOCATION")
        names.append(name)
    return tuple(names)


def _source(resolved: str | None, name: str, version: str | None, *, link: bool, alias: bool) -> SourceKind:
    if alias:
        return SourceKind.OTHER_UNSUPPORTED
    if link:
        # A lockfile link target is a path, not a manifest GitHub shorthand.
        if (resolved or "").lower().startswith(("file:", "link:", "./", "../", "/", "~/")):
            return SourceKind.LOCAL_PATH
        return SourceKind.WORKSPACE
    if not resolved:
        return SourceKind.UNKNOWN
    _, hint, _ = classify_spec(resolved)
    if hint in (SourceKind.GIT, SourceKind.LOCAL_PATH, SourceKind.WORKSPACE):
        return hint
    try:
        url = urlsplit(resolved)
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            return SourceKind.OTHER_UNSUPPORTED
        suffix = name.rsplit("/", 1)[-1]
        expected = f"/{name}/-/{suffix}-{version}.tgz"
        if version is None or not unquote(url.path).endswith(expected):
            return SourceKind.OTHER_UNSUPPORTED
        if url.netloc == "registry.npmjs.org" and unquote(url.path) == expected:
            if not url.query and not url.fragment:
                return SourceKind.PUBLIC_NPM
            return SourceKind.OTHER_UNSUPPORTED
        return SourceKind.PRIVATE_REGISTRY
    except ValueError:
        return SourceKind.OTHER_UNSUPPORTED


def _flag(obj: dict[str, Any], name: str) -> bool:
    flag = obj.get(name, False)
    if type(flag) is not bool:
        raise InputError("INVALID_LOCK_PACKAGE_FLAG")
    return flag


def _package(
    location: str, hierarchy: tuple[str, ...], obj: Any,
) -> tuple[LockedPackage, list[LockIssue]]:
    if not isinstance(obj, dict):
        raise InputError("INVALID_LOCK_PACKAGE")
    name = hierarchy[-1]
    actual_name = optional_text(obj, "name")
    version = optional_text(obj, "version")
    resolved = optional_text(obj, "resolved")
    link = _flag(obj, "link")
    alias = actual_name is not None and actual_name != name
    candidate = version.strip() if version is not None and exact_version(version) else None
    source = _source(resolved, name, candidate, link=link, alias=alias)
    if candidate is not None and source not in (
        SourceKind.UNKNOWN, SourceKind.PUBLIC_NPM, SourceKind.PRIVATE_REGISTRY
    ):
        candidate = None
    dev = _flag(obj, "dev")
    optional = _flag(obj, "optional")
    peer = _flag(obj, "peer")
    # npm marks overlap between the dev and optional trees with devOptional.
    overlap = _flag(obj, "devOptional")
    flags = tuple(
        label for label, present in (
            ("DEV", dev or overlap), ("OPTIONAL", optional or overlap), ("PEER", peer),
        ) if present
    )
    issues = []
    try:
        declarations = read_declarations(obj)
    except InputError as error:
        declarations = ()
        issues.append(LockIssue(error.code, location))
    try:
        license_declaration = optional_text(obj, "license")
    except InputError:
        license_declaration = None
        issues.append(LockIssue("INVALID_LICENSE_DECLARATION", location))
    return LockedPackage(
        name, location, hierarchy, candidate, source, flags, declarations, license_declaration,
    ), issues


def parse_lockfile(data: bytes, limits: InputLimits = InputLimits()) -> Lockfile:
    obj = read_json_object(data, limits)
    version = obj.get("lockfileVersion")
    if type(version) is not int or version not in (2, 3):
        raise InputError("UNSUPPORTED_LOCK_VERSION")
    packages = obj.get("packages")
    if not isinstance(packages, dict) or not isinstance(packages.get(""), dict):
        raise InputError("INVALID_LOCK_ROOT")
    root = read_manifest_fields(packages[""])
    top_name = optional_text(obj, "name")
    top_version = optional_text(obj, "version")
    if (top_name is not None and root.name is not None and top_name != root.name) or (
        top_version is not None and root.version is not None and top_version != root.version
    ):
        raise InputError("LOCK_ROOT_IDENTITY_MISMATCH")
    if top_name is not None and not package_name(top_name):
        raise InputError("INVALID_PACKAGE_NAME")
    if top_version is not None and not exact_version(top_version):
        raise InputError("INVALID_ROOT_VERSION")
    root = Manifest(root.name or top_name, root.version or top_version, root.license, root.declarations)

    inventory = []
    issues = []
    for location, record in packages.items():
        if location == "":
            continue
        try:
            hierarchy = installation_hierarchy(location)
        except InputError as error:
            issues.append(LockIssue(error.code))
            continue
        try:
            package, package_issues = _package(location, hierarchy, record)
        except InputError as error:
            issues.append(LockIssue(error.code, location))
            continue
        issues.extend(package_issues)
        if package.source_kind not in (
            SourceKind.UNKNOWN, SourceKind.PUBLIC_NPM
        ):
            issues.append(LockIssue("UNSUPPORTED_SOURCE", location))
        if package.resolved_version is None:
            issues.append(LockIssue("LOCK_PACKAGE_VERSION_UNVERIFIED", location))
        inventory.append(package)
    return Lockfile(version, root, tuple(inventory), tuple(issues))
