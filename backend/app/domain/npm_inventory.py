"""Construct a statically supported npm graph and find roles by BFS."""

from collections import defaultdict, deque
from dataclasses import dataclass
from itertools import chain
from typing import Iterable, Literal

from app.domain.license_evidence import LicenseEvidence
from app.domain.npm_inputs import Declaration, DependencyKind, Manifest, SourceKind, SpecKind
from app.domain.npm_lockfile import LockedPackage, Lockfile
from app.domain.npm_semver import satisfies

MetadataStatus = Literal["NOT_REQUESTED", "INELIGIBLE", "FOUND", "NOT_FOUND", "NO_LICENSE", "UNAVAILABLE", "RESPONSE_MISMATCH"]
Role = Literal["DIRECT", "TRANSITIVE", "UNKNOWN"]
EdgeStatus = Literal["CONFIRMED", "DECLARED_ONLY", "UNRESOLVED"]
Flag = Literal["DEV", "OPTIONAL", "PEER"]
FLAG_ORDER: tuple[Flag, ...] = ("DEV", "OPTIONAL", "PEER")


@dataclass(frozen=True, slots=True)
class Dependency:
    # Persistence will map these analysis-local keys to UUIDs in a later task.
    node_key: str
    name: str
    location: str | None
    resolved_version: str | None
    source_kind: SourceKind
    role: Role
    flags: tuple[str, ...] = ()
    raw_license: str | None = None
    metadata_status: MetadataStatus = "NOT_REQUESTED"
    license_evidence: tuple[LicenseEvidence, ...] = ()


@dataclass(frozen=True, slots=True)
class Relation:
    parent_key: str | None
    target_key: str | None
    requested_name: str
    declared_spec: str | None
    kind: DependencyKind
    status: EdgeStatus
    reason_code: str | None = None


@dataclass(frozen=True, slots=True)
class Inventory:
    dependencies: tuple[Dependency, ...] = ()
    relations: tuple[Relation, ...] = ()


def _flags(values: Iterable[str]) -> tuple[str, ...]:
    observed = set(values)
    return tuple(flag for flag in FLAG_ORDER if flag in observed)


def manifest_inventory(manifest: Manifest) -> Inventory:
    by_name = defaultdict(list)
    relations = []
    for item in manifest.declarations:
        by_name[item.name].append(item)
        reason = "DECLARATION_SHADOWED" if item.shadowed else None
        if reason is None and item.declared_spec is None:
            reason = "SPEC_NOT_RETAINED"
        relations.append(
            Relation(
                None, f"manifest:{item.name}", item.name, item.declared_spec,
                item.kind, "DECLARED_ONLY", reason,
            )
        )
    dependencies = []
    for name, items in by_name.items():
        sources = {item.source_kind for item in items if not item.shadowed}
        dependencies.append(
            Dependency(
                f"manifest:{name}", name, None, None,
                next(iter(sources)) if len(sources) == 1 else SourceKind.UNKNOWN,
                "DIRECT", _flags(item.kind for item in items),
            )
        )
    return Inventory(tuple(dependencies), tuple(relations))


def _nearest(
    index: dict[tuple[str, ...], LockedPackage],
    parent: LockedPackage | None,
    item: Declaration,
) -> LockedPackage | None:
    hierarchy = parent.hierarchy if parent else ()
    depth = len(hierarchy)
    if depth and item.kind == DependencyKind.PEER:
        depth -= 1
    for level in range(depth, -1, -1):
        candidate = index.get((*hierarchy[:level], item.name))
        if candidate is not None:
            return candidate
    return None


def _verification_failure(item: Declaration, target: LockedPackage | None) -> str | None:
    if item.shadowed:
        return "DECLARATION_SHADOWED"
    if item.spec_kind == SpecKind.UNSUPPORTED:
        return "UNSUPPORTED_SOURCE"
    if target is None:
        if item.optional_peer:
            return "OPTIONAL_PEER_ABSENT"
        if item.kind == DependencyKind.OPTIONAL:
            return "OPTIONAL_TARGET_ABSENT"
        return "TARGET_NOT_FOUND"
    if target.resolved_version is None:
        return "TARGET_VERSION_UNVERIFIED"
    if item.spec_kind not in (SpecKind.EXACT, SpecKind.RANGE) or item.declared_spec is None:
        return "SPEC_NOT_VERIFIABLE"
    match = satisfies(target.resolved_version, item.declared_spec.strip())
    if match is None:
        return "SPEC_NOT_VERIFIABLE"
    return None if match else "TARGET_VERSION_MISMATCH"


def _relations(lockfile: Lockfile) -> tuple[Relation, ...]:
    index = {package.hierarchy: package for package in lockfile.packages}
    declarations = chain(
        [(None, lockfile.root.declarations)],
        ((package, package.declarations) for package in lockfile.packages),
    )
    relations = []
    for parent, items in declarations:
        for item in items:
            target = _nearest(index, parent, item)
            reason = _verification_failure(item, target)
            relations.append(
                Relation(
                    parent.node_key if parent else None,
                    target.node_key if target is not None and reason is None else None,
                    item.name, item.declared_spec, item.kind,
                    "CONFIRMED" if reason is None else "UNRESOLVED", reason,
                )
            )
    return tuple(relations)


def _roles_and_flags(relations: tuple[Relation, ...]) -> tuple[set[str], set[str], dict[str, set[str]]]:
    adjacency = defaultdict(list)
    incoming_flags = defaultdict(set)
    for edge in relations:
        if edge.target_key is not None:
            adjacency[edge.parent_key].append(edge.target_key)
            incoming_flags[edge.target_key].add(edge.kind)
    direct = set(adjacency[None])
    reachable = set(direct)
    queue = deque(direct)
    while queue:
        for target in adjacency[queue.popleft()]:
            if target not in reachable:
                reachable.add(target)
                queue.append(target)
    return direct, reachable, incoming_flags


def lock_inventory(lockfile: Lockfile) -> Inventory:
    relations = _relations(lockfile)
    direct, reachable, incoming_flags = _roles_and_flags(relations)
    dependencies = []
    for package in lockfile.packages:
        key = package.node_key
        role: Role = "UNKNOWN"
        if key in direct:
            role = "DIRECT"
        elif key in reachable:
            role = "TRANSITIVE"
        dependencies.append(
            Dependency(
                key, package.name, package.location, package.resolved_version,
                package.source_kind, role,
                _flags((*package.flags, *incoming_flags.get(key, ()))), package.license,
            )
        )
    return Inventory(tuple(dependencies), relations)
