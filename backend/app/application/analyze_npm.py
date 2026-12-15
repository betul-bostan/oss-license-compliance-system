"""Select the static analysis scope from the two npm input parts."""

from dataclasses import dataclass, replace
from datetime import UTC, datetime
from typing import Callable, Literal, TypeVar

from app.application.registry_enrichment import RegistryReader, enrich_inventory
from app.domain.input_limits import InputLimits
from app.domain.license_evidence import LicenseEvidence, evidence_conflicts, normalize_evidence
from app.domain.npm_inputs import InputError, Manifest, SpecKind, parse_manifest
from app.domain.npm_inventory import Inventory, lock_inventory, manifest_inventory
from app.domain.npm_lockfile import parse_lockfile
from app.domain.spdx_parser import SpdxLimits
from app.settings import input_limits_from_env, registry_request_limit_from_env, spdx_limits_from_env

InputMode = Literal["LOCKED", "LOCK_ONLY", "MANIFEST_ONLY", "INPUT_CONFLICT"]
Completeness = Literal["AVAILABLE", "PARTIAL", "CONFLICT"]
InputFile = Literal["MANIFEST", "LOCKFILE"]
Status = Literal["VALID", "INVALID", "UNSUPPORTED", "NOT_PROVIDED"]
T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class FileStatus:
    file: InputFile
    status: Status
    reason_code: str | None = None


class NoUsableInput(InputError):
    def __init__(self, file_statuses: tuple[FileStatus, FileStatus]) -> None:
        super().__init__("NO_USABLE_INPUT")
        self.file_statuses = file_statuses


@dataclass(frozen=True, slots=True)
class Diagnostic:
    code: str
    file: InputFile | None = None
    node_key: str | None = None


@dataclass(frozen=True, slots=True)
class NpmAnalysis:
    input_mode: InputMode
    completeness: Completeness
    root_name: str | None
    lockfile_version: int | None
    file_statuses: tuple[FileStatus, FileStatus]
    diagnostics: tuple[Diagnostic, ...]
    inventory: Inventory
    root_license_evidence: tuple[LicenseEvidence, ...] = ()


def _parse(
    kind: InputFile,
    data: bytes | None,
    parser: Callable[[bytes, InputLimits], T],
    limits: InputLimits,
) -> tuple[T | None, FileStatus]:
    if data is None:
        return None, FileStatus(kind, "NOT_PROVIDED")
    try:
        return parser(data, limits), FileStatus(kind, "VALID")
    except InputError as error:
        status = "UNSUPPORTED" if error.code == "UNSUPPORTED_LOCK_VERSION" else "INVALID"
        return None, FileStatus(kind, status, error.code)


def _compare_roots(manifest: Manifest, locked: Manifest) -> Literal["MATCH", "MISMATCH", "UNVERIFIED"]:
    unverified = False
    for left, right in ((manifest.name, locked.name), (manifest.version, locked.version)):
        if left is not None and right is not None and left != right:
            return "MISMATCH"
        if (left is None) != (right is None):
            unverified = True
    left_items = {(item.name, item.kind): item for item in manifest.declarations if not item.shadowed}
    right_items = {(item.name, item.kind): item for item in locked.declarations if not item.shadowed}
    if left_items.keys() != right_items.keys():
        return "MISMATCH"
    for key, left in left_items.items():
        right = right_items[key]
        if left.source_kind != right.source_kind or left.optional_peer != right.optional_peer:
            return "MISMATCH"
        if left.declared_spec is None or right.declared_spec is None:
            unverified = True
        elif left.declared_spec != right.declared_spec:
            return "MISMATCH"
    return "UNVERIFIED" if unverified else "MATCH"


def _root_license_evidence(
    manifest: Manifest | None, lock_root: Manifest | None, observed_at: datetime, limits: SpdxLimits,
) -> tuple[LicenseEvidence, ...]:
    items = []
    if manifest is not None:
        items.append(LicenseEvidence("MANIFEST", "package.json.license", manifest.version, observed_at, manifest.license))
    if lock_root is not None:
        items.append(LicenseEvidence("LOCKFILE", 'packages[""].license', lock_root.version, observed_at, lock_root.license))
    return tuple(normalize_evidence(item, limits) for item in items)


def analyze_npm(
    manifest_data: bytes | None,
    lockfile_data: bytes | None = None,
    *,
    limits: InputLimits | None = None,
    registry: RegistryReader | None = None,
) -> NpmAnalysis:
    if limits is None:
        limits = input_limits_from_env()
    manifest, manifest_status = _parse("MANIFEST", manifest_data, parse_manifest, limits)
    lockfile, lock_status = _parse("LOCKFILE", lockfile_data, parse_lockfile, limits)
    files = (manifest_status, lock_status)
    diagnostics = [Diagnostic(file.reason_code, file.file) for file in files if file.reason_code]
    if lockfile is None and manifest is None:
        raise NoUsableInput(files)
    observed_at = datetime.now(UTC)
    spdx_limits = spdx_limits_from_env()
    root_evidence = _root_license_evidence(manifest, lockfile.root if lockfile else None, observed_at, spdx_limits)
    if lockfile is None and manifest is not None:
        diagnostics.extend(
            Diagnostic("UNSUPPORTED_SOURCE", "MANIFEST", f"manifest:{item.name}")
            for item in manifest.declarations if item.spec_kind == SpecKind.UNSUPPORTED
        )
        inventory = manifest_inventory(manifest)
        if registry is not None:
            inventory = replace(inventory, dependencies=tuple(
                replace(node, metadata_status="INELIGIBLE") for node in inventory.dependencies
            ))
        return NpmAnalysis(
            "MANIFEST_ONLY", "PARTIAL", manifest.name, None, files,
            (*diagnostics, Diagnostic("MANIFEST_SCOPE_ONLY", "MANIFEST")),
            inventory, root_evidence,
        )

    assert lockfile is not None
    mode: InputMode = "LOCK_ONLY" if manifest is None else "LOCKED"
    if manifest is None:
        diagnostics.append(Diagnostic("MANIFEST_NOT_VERIFIED", "LOCKFILE"))
    else:
        comparison = _compare_roots(manifest, lockfile.root)
        if comparison == "MISMATCH":
            return NpmAnalysis(
                "INPUT_CONFLICT", "CONFLICT", None, None, files,
                (Diagnostic("ROOT_DECLARATION_MISMATCH"),), Inventory(), root_evidence,
            )
        if comparison == "UNVERIFIED":
            diagnostics.append(Diagnostic("ROOT_DECLARATIONS_UNVERIFIED", "LOCKFILE"))
        # A lockfile may omit a root runtime declaration shadowed by an optional one.
        # Preserve the original manifest declaration without treating it as an active edge.
        shadows = {(item.name, item.kind): item for item in manifest.declarations if item.shadowed}
        if shadows:
            declared = tuple(
                item for item in lockfile.root.declarations
                if (item.name, item.kind) not in shadows
            )
            root = replace(lockfile.root, declarations=declared + tuple(shadows.values()))
            lockfile = replace(lockfile, root=root)

    inventory = lock_inventory(lockfile)
    diagnostics.extend(
        Diagnostic(issue.code, "LOCKFILE", f"lock:{issue.location}" if issue.location else None)
        for issue in lockfile.issues
    )
    diagnostics.extend(
        Diagnostic(edge.reason_code, "LOCKFILE", edge.parent_key)
        for edge in inventory.relations
        if edge.reason_code and edge.reason_code != "DECLARATION_SHADOWED"
    )
    if evidence_conflicts(root_evidence):
        diagnostics.append(Diagnostic("LICENSE_EVIDENCE_CONFLICT"))
    inventory = replace(inventory, dependencies=tuple(
        replace(node, license_evidence=(LicenseEvidence(
            "LOCKFILE", f"packages[{node.location}].license",
            node.resolved_version, observed_at, node.raw_license,
        ),))
        for node in inventory.dependencies
    ))
    if registry is not None:
        inventory, issues = enrich_inventory(
            inventory, registry, max_requests=registry_request_limit_from_env(),
        )
        diagnostics.extend(Diagnostic(code, node_key=key) for key, code in issues)
    normalized_nodes = []
    for node in inventory.dependencies:
        evidence = tuple(normalize_evidence(item, spdx_limits) for item in node.license_evidence)
        if evidence_conflicts(evidence):
            diagnostics.append(Diagnostic("LICENSE_EVIDENCE_CONFLICT", node_key=node.node_key))
        normalized_nodes.append(replace(node, raw_license=evidence[0].raw_declaration, license_evidence=evidence))
    inventory = replace(inventory, dependencies=tuple(normalized_nodes))
    completeness = "PARTIAL" if diagnostics else "AVAILABLE"
    return NpmAnalysis(
        mode, completeness, lockfile.root.name or (manifest.name if manifest else None),
        lockfile.version, files, tuple(diagnostics), inventory, root_evidence,
    )
