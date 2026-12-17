from copy import deepcopy
import json
from pathlib import Path
import socket
import subprocess

import pytest

from app.application.analyze_npm import NoUsableInput, analyze_npm
from app.domain.npm_inputs import DependencyKind, InputError, SourceKind
from app.domain.npm_lockfile import installation_hierarchy, parse_lockfile

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def documents() -> tuple[dict, dict]:
    lock = json.loads((FIXTURES / "package-lock.json").read_bytes())
    return deepcopy(lock["packages"][""]), lock


def encode(document: dict) -> bytes:
    return json.dumps(document).encode()


def test_v2_and_v3_produce_same_inventory_from_packages(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    v3 = analyze_npm(encode(manifest), encode(lock))
    lock["lockfileVersion"] = 2
    lock["dependencies"] = {"legacy-only": {"version": "9.0.0"}}
    v2 = analyze_npm(encode(manifest), encode(lock))
    assert v2.input_mode == v3.input_mode == "LOCKED"
    assert (v2.lockfile_version, v3.lockfile_version) == (2, 3)
    assert v2.inventory == v3.inventory
    assert all(node.name != "legacy-only" for node in v2.inventory.dependencies)


def test_graph_preserves_location_role_cycle_and_unresolved_targets(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    result = analyze_npm(encode(manifest), encode(lock))
    nodes = {item.location: item for item in result.inventory.dependencies}
    edges = {(edge.parent_key, edge.requested_name, edge.kind): edge for edge in result.inventory.relations}
    assert result.completeness == "PARTIAL"
    assert nodes["node_modules/a"].role == "DIRECT"
    assert nodes["node_modules/a"].raw_license == "MIT"
    assert nodes["node_modules/a"].source_kind == SourceKind.PUBLIC_NPM
    assert nodes["node_modules/a"].metadata_status == "NOT_REQUESTED"
    assert nodes["node_modules/shared"].resolved_version == "1.2.0"
    assert nodes["node_modules/shared"].role == "DIRECT"
    nested = nodes["node_modules/a/node_modules/shared"]
    assert (nested.resolved_version, nested.role) == ("2.1.0", "TRANSITIVE")
    back_edge = edges[nested.node_key, "a", DependencyKind.RUNTIME]
    assert back_edge.target_key == nodes["node_modules/a"].node_key
    assert edges["lock:node_modules/a", "missing", DependencyKind.RUNTIME].reason_code == "TARGET_NOT_FOUND"
    assert edges["lock:node_modules/a", "missing", DependencyKind.RUNTIME].target_key is None
    known_keys = {node.node_key for node in nodes.values()}
    assert all(edge.target_key is None or edge.target_key in known_keys for edge in edges.values())


def test_peer_search_uses_parent_scope_and_optional_override(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    result = analyze_npm(encode(manifest), encode(lock))
    nodes = {item.location: item for item in result.inventory.dependencies}
    edges = {(edge.parent_key, edge.requested_name, edge.kind): edge for edge in result.inventory.relations}
    peer = edges["lock:node_modules/a", "@example/peer", DependencyKind.PEER]
    assert peer.target_key == "lock:node_modules/@example/peer"
    assert nodes["node_modules/@example/peer"].flags == ("PEER",)
    assert nodes["node_modules/a/node_modules/@example/peer"].role == "UNKNOWN"
    assert edges["lock:node_modules/a", "optional-peer", DependencyKind.PEER].reason_code == "OPTIONAL_PEER_ABSENT"
    shadowed = edges[None, "tool", DependencyKind.RUNTIME]
    assert (shadowed.declared_spec, shadowed.target_key, shadowed.reason_code) == (
        "^1.0.0", None, "DECLARATION_SHADOWED"
    )
    chosen = edges[None, "tool", DependencyKind.OPTIONAL]
    assert chosen.status == "CONFIRMED" and chosen.target_key == "lock:node_modules/tool"
    assert nodes["node_modules/tool"].flags == ("OPTIONAL",)


def test_incompatible_nearest_does_not_fall_back(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    packages = lock["packages"]
    packages["node_modules/a"]["dependencies"]["shared"] = "^1.0.0"
    result = analyze_npm(encode(manifest), encode(lock))
    for edge in result.inventory.relations:
        if edge.parent_key == "lock:node_modules/a" and edge.requested_name == "shared":
            assert edge.reason_code == "TARGET_VERSION_MISMATCH"
            assert edge.target_key is None
            break
    else:
        pytest.fail("Missing relationship observation")


def test_manifest_only_never_invents_an_installed_version(monkeypatch: pytest.MonkeyPatch) -> None:
    def no_external_effect(*_args: object, **_kwargs: object) -> None:
        pytest.fail("Static analysis started an external action")

    monkeypatch.setattr(socket, "socket", no_external_effect)
    monkeypatch.setattr(subprocess, "Popen", no_external_effect)
    result = analyze_npm((FIXTURES / "package.json").read_bytes())
    assert result.input_mode == "MANIFEST_ONLY"
    assert result.completeness == "PARTIAL"
    assert result.lockfile_version is None
    assert result.file_statuses[1].status == "NOT_PROVIDED"
    assert len(result.inventory.dependencies) == 5
    assert all(item.resolved_version is None and item.location is None for item in result.inventory.dependencies)
    exact = next(item for item in result.inventory.relations if item.declared_spec == "2.0.0")
    assert exact.status == "DECLARED_ONLY" and exact.target_key == "manifest:tool"


@pytest.mark.parametrize(
    ("key", "value", "reason"),
    [
        ("lockfileVersion", 1, "UNSUPPORTED_LOCK_VERSION"),
        ("lockfileVersion", True, "UNSUPPORTED_LOCK_VERSION"),
        ("packages", [], "INVALID_LOCK_ROOT"),
        ("packages", {"node_modules/x": {}}, "INVALID_LOCK_ROOT"),
    ],
)
def test_invalid_lock_falls_back_only_with_valid_manifest(
    documents: tuple[dict, dict], key: str, value: object, reason: str,
) -> None:
    manifest, lock = documents
    lock[key] = value
    result = analyze_npm(encode(manifest), encode(lock))
    assert result.input_mode == "MANIFEST_ONLY" and result.lockfile_version is None
    assert result.file_statuses[1].reason_code == reason
    with pytest.raises(NoUsableInput) as error:
        analyze_npm(None, encode(lock))
    assert error.value.file_statuses[1].reason_code == reason


@pytest.mark.parametrize("broken_manifest", [None, b"{"])
def test_lock_only_for_absent_or_invalid_manifest(
    documents: tuple[dict, dict], broken_manifest: bytes | None,
) -> None:
    _, lock = documents
    result = analyze_npm(broken_manifest, encode(lock))
    assert result.input_mode == "LOCK_ONLY" and result.completeness == "PARTIAL"
    assert result.file_statuses[0].status == ("NOT_PROVIDED" if broken_manifest is None else "INVALID")
    assert any(item.code == "MANIFEST_NOT_VERIFIED" for item in result.diagnostics)


def test_mismatched_root_does_not_merge_inventories(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    manifest["dependencies"]["a"] = "^2.0.0"
    result = analyze_npm(encode(manifest), encode(lock))
    assert result.input_mode == "INPUT_CONFLICT" and result.completeness == "CONFLICT"
    assert result.lockfile_version is None
    assert not result.inventory.dependencies and not result.inventory.relations
    assert result.diagnostics[0].code == "ROOT_DECLARATION_MISMATCH"


def test_known_empty_graph_is_available() -> None:
    result = analyze_npm(b"{}", b'{"lockfileVersion":3,"packages":{"":{}}}')
    assert result.input_mode == "LOCKED" and result.completeness == "AVAILABLE"
    assert not result.inventory.dependencies


@pytest.mark.parametrize("location", ["../node_modules/x", "node_modules//x", "/node_modules/x", "node_modules/a/../x", "node_modules/@scope", "node_modules/a\\b"])
def test_noncanonical_locations_are_not_filesystem_paths(location: str) -> None:
    with pytest.raises(InputError, match="INVALID_PACKAGE_LOCATION"):
        installation_hierarchy(location)


def test_local_link_private_origin_and_unverified_version() -> None:
    lock = {
        "lockfileVersion": 3,
        "packages": {
            "": {"dependencies": {"workspace": "workspace:*", "remote": "1.2.0", "unknown": "*"}},
            "node_modules/workspace": {"resolved": "packages/example", "link": True},
            "node_modules/remote": {
                "version": "1.2.0", "resolved": "https://private.invalid/remote/-/remote-1.2.0.tgz",
            },
            "node_modules/unknown": {},
            "node_modules/alias": {"name": "real", "version": "1.2.0"},
        },
    }
    result = analyze_npm(None, encode(lock))
    nodes = {item.name: item for item in result.inventory.dependencies}
    assert (nodes["workspace"].source_kind, nodes["workspace"].resolved_version) == (SourceKind.WORKSPACE, None)
    assert (nodes["remote"].source_kind, nodes["remote"].resolved_version) == (SourceKind.PRIVATE_REGISTRY, "1.2.0")
    assert nodes["unknown"].resolved_version is None
    assert nodes["alias"].source_kind == SourceKind.OTHER_UNSUPPORTED
    assert any(issue.code == "LOCK_PACKAGE_VERSION_UNVERIFIED" for issue in result.diagnostics)


def test_invalid_package_location_is_excluded_without_losing_safe_neighbor() -> None:
    lockfile = parse_lockfile(
        b'{"lockfileVersion":3,"packages":{"":{},"node_modules/../x":{"version":"1.0.0"},'
        b'"node_modules/x":{"version":"1.0.0"}}}'
    )
    assert tuple(item.location for item in lockfile.packages) == ("node_modules/x",)
    assert [item.code for item in lockfile.issues] == ["INVALID_PACKAGE_LOCATION"]


def test_shadowed_manifest_declaration_survives_lock_omission(documents: tuple[dict, dict]) -> None:
    manifest, lock = documents
    del lock["packages"][""]["dependencies"]["tool"]
    result = analyze_npm(encode(manifest), encode(lock))
    assert result.input_mode == "LOCKED"
    item = next(
        edge for edge in result.inventory.relations
        if edge.parent_key is None and edge.requested_name == "tool"
        and edge.kind == DependencyKind.RUNTIME
    )
    assert item.declared_spec == "^1.0.0" and item.reason_code == "DECLARATION_SHADOWED"


def test_lockfile_rejects_duplicate_package_keys() -> None:
    with pytest.raises(InputError, match="DUPLICATE_KEY"):
        parse_lockfile(b'{"lockfileVersion":3,"packages":{"":{},"node_modules/x":{},"node_modules/x":{}}}')


def test_dev_optional_overlap_preserves_both_observed_roles() -> None:
    result = analyze_npm(
        None,
        b'{"lockfileVersion":2,"packages":{"":{},"node_modules/x":{"version":"1.0.0","devOptional":true}}}',
    )
    node, = result.inventory.dependencies
    assert node.flags == ("DEV", "OPTIONAL")
    assert node.role == "UNKNOWN"


def test_bad_optional_metadata_does_not_drop_lock_inventory() -> None:
    result = analyze_npm(
        None,
        b'{"lockfileVersion":3,"packages":{"":{},"node_modules/a":'
        b'{"version":"1.2.0","license":{"type":"MIT"},"dependencies":{"bad":null}}}}',
    )
    node, = result.inventory.dependencies
    assert node.resolved_version == "1.2.0" and node.raw_license is None
    assert {"INVALID_LICENSE_DECLARATION", "INVALID_DEPENDENCY_SPEC"} <= {
        diagnostic.code for diagnostic in result.diagnostics
    }


def test_entry_point_uses_configured_file_limit(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OSS_MAX_JSON_BYTES", "2")
    assert analyze_npm(b"{}").input_mode == "MANIFEST_ONLY"
    with pytest.raises(NoUsableInput) as error:
        analyze_npm(b" {}")
    assert error.value.file_statuses[0].reason_code == "FILE_TOO_LARGE"


@pytest.mark.parametrize("version,spec,accepted", [
    ("0.0.5", "^0.0.4", False),
    ("1.2.4-rc.1", ">=1.2.3-rc.1 <2", False),
    ("1.2.3-rc.2", ">=1.2.3-rc.1 <2", True),
    ("1.2.3+dist.7", "1.2.3", True),
])
def test_transitive_range_does_not_invent_an_edge(documents, version, spec, accepted):
    manifest, lock = documents
    packages = lock["packages"]
    packages["node_modules/a"]["dependencies"]["shared"] = spec
    location = "node_modules/a/node_modules/shared"
    packages[location]["version"] = version
    inventory = analyze_npm(encode(manifest), encode(lock)).inventory
    edge, = (e for e in inventory.relations
             if e.parent_key == "lock:node_modules/a" and e.requested_name == "shared")
    node, = (n for n in inventory.dependencies if n.location == location)
    assert node.resolved_version == version
    if accepted:
        assert edge.target_key == node.node_key and node.role == "TRANSITIVE"
    else:
        assert edge.target_key is None and edge.reason_code == "TARGET_VERSION_MISMATCH"
