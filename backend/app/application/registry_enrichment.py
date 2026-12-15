"""Enrich exact public npm versions while retaining static inventory."""

from dataclasses import dataclass, replace
from datetime import UTC, datetime
from typing import Protocol

from app.domain.license_evidence import LicenseEvidence
from app.domain.npm_inputs import SourceKind, package_name
from app.domain.npm_inventory import Inventory, MetadataStatus
from app.domain.npm_semver import exact_version


@dataclass(frozen=True, slots=True)
class RegistryResult:
    status: MetadataStatus
    source_ref: str | None = None
    raw_license: str | None = None
    reason_code: str | None = None


class RegistryReader(Protocol):
    def read_version(self, name: str, version: str) -> RegistryResult: ...


def enrich_inventory(
    inventory: Inventory, registry: RegistryReader, *, max_requests: int,
) -> tuple[Inventory, tuple[tuple[str, str], ...]]:
    seen: dict[tuple[str, str], RegistryResult] = {}
    nodes = []
    issues = []
    for node in inventory.dependencies:
        version = node.resolved_version
        if (
            node.source_kind != SourceKind.PUBLIC_NPM
            or not node.location
            or version is None
            or not exact_version(version)
            or not package_name(node.name)
        ):
            nodes.append(replace(node, metadata_status="INELIGIBLE"))
            continue

        key = (node.name, version)
        result = seen.get(key)
        if result is None:
            if len(seen) >= max_requests:
                result = RegistryResult("UNAVAILABLE", reason_code="REGISTRY_REQUEST_LIMIT")
            else:
                result = registry.read_version(*key)
                seen[key] = result
        evidence = node.license_evidence
        if result.source_ref is not None and result.status in ("FOUND", "NO_LICENSE"):
            evidence += (LicenseEvidence(
                "REGISTRY", result.source_ref, version, datetime.now(UTC), result.raw_license,
            ),)
        if result.reason_code:
            issues.append((node.node_key, result.reason_code))
        nodes.append(replace(node, metadata_status=result.status, license_evidence=evidence))
    return replace(inventory, dependencies=tuple(nodes)), tuple(issues)
