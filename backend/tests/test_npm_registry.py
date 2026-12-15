import json

import httpx
import pytest

from app.application.analyze_npm import analyze_npm
from app.infrastructure.npm_registry import NpmRegistryClient, RegistryLimits


def test_exact_scoped_request_with_duplicate_locations() -> None:
    name = "@scope/example"
    version = "1.2.3"
    observed = []

    def handler(request: httpx.Request) -> httpx.Response:
        observed.append(request)
        return httpx.Response(200, json={"name": name, "version": version, "license": "Apache-2.0"})

    entry = {
        "version": version, "license": "MIT",
        "resolved": f"https://registry.npmjs.org/{name}/-/example-{version}.tgz",
    }
    packages = {
        "": {"dependencies": {name: "1.2.3"}},
        f"node_modules/{name}": entry,
        f"node_modules/parent/node_modules/{name}": entry,
        "node_modules/private": {"version": "1.2.3", "resolved": "https://private.invalid/private/-/private-1.2.3.tgz"},
    }
    with NpmRegistryClient(transport=httpx.MockTransport(handler)) as client:
        result = analyze_npm(None, json.dumps({"lockfileVersion": 3, "packages": packages}).encode(), registry=client)
    request, = observed
    assert request.method == "GET"
    assert request.url.host == "registry.npmjs.org"
    assert request.url.raw_path == b"/@scope%2Fexample/1.2.3"
    assert "authorization" not in request.headers
    first, second, private = result.inventory.dependencies
    for node in (first, second):
        assert node.metadata_status == "FOUND"
        assert node.raw_license == "MIT"
        assert [(item.source_kind, item.raw_declaration) for item in node.license_evidence] == [
            ("LOCKFILE", "MIT"), ("REGISTRY", "Apache-2.0")
        ]
        assert node.license_evidence[1].observed_version == version
    assert private.metadata_status == "INELIGIBLE"
    assert sum(item.code == "LICENSE_EVIDENCE_CONFLICT" for item in result.diagnostics) == 2


@pytest.mark.parametrize(
    ("response", "status", "reason"),
    [
        (httpx.Response(404), "NOT_FOUND", "REGISTRY_VERSION_NOT_FOUND"),
        (httpx.Response(302, headers={"Location": "https://other.invalid/"}), "UNAVAILABLE", "REGISTRY_HTTP_ERROR"),
        (httpx.Response(200, content=b'{"name":"alpha","name":"other"}'), "UNAVAILABLE", "REGISTRY_INVALID_JSON"),
        (httpx.Response(200, json={"name": "alpha", "version": "1.2.4"}), "RESPONSE_MISMATCH", "REGISTRY_IDENTITY_MISMATCH"),
        (httpx.Response(200, json={"name": "other", "version": "1.2.3"}), "RESPONSE_MISMATCH", "REGISTRY_IDENTITY_MISMATCH"),
        (httpx.Response(200, json={"name": "alpha", "version": "1.2.3"}), "NO_LICENSE", "REGISTRY_LICENSE_MISSING"),
        (httpx.Response(200, content=b" " * 130), "UNAVAILABLE", "REGISTRY_RESPONSE_TOO_LARGE"),
        (httpx.Response(200, headers={"Content-Encoding": "gzip"}), "UNAVAILABLE", "REGISTRY_UNSUPPORTED_ENCODING"),
    ],
)
def test_registry_failure_returns_distinct_status(response: httpx.Response, status: str, reason: str) -> None:
    requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return response

    with NpmRegistryClient(RegistryLimits(max_response_bytes=128), transport=httpx.MockTransport(handler)) as client:
        result = client.read_version("alpha", "1.2.3")
    assert (result.status, result.reason_code) == (status, reason)
    assert len(requests) == 1


@pytest.mark.parametrize("error", [httpx.ConnectError, httpx.ReadTimeout])
def test_transport_error_keeps_static_inventory(error: type[httpx.RequestError]) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise error("network unavailable", request=request)

    lock = b'''{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{
      "version":"1.0.0","resolved":"https://registry.npmjs.org/a/-/a-1.0.0.tgz","license":"MIT"}}}'''
    with NpmRegistryClient(transport=httpx.MockTransport(handler)) as client:
        result = analyze_npm(None, lock, registry=client)
    node, = result.inventory.dependencies
    assert node.resolved_version == "1.0.0"
    assert node.raw_license == "MIT"
    assert node.metadata_status == "UNAVAILABLE"
    assert result.completeness == "PARTIAL"


def test_manifest_only_ineligible_requests_and_budget_make_no_calls(monkeypatch: pytest.MonkeyPatch) -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        pytest.fail("unexpected registry request")

    monkeypatch.setenv("OSS_MAX_REGISTRY_REQUESTS", "0")
    lock = b'''{"lockfileVersion":3,"packages":{"":{},"node_modules/a":{
      "version":"1.0.0","resolved":"https://registry.npmjs.org/a/-/a-1.0.0.tgz"}}}'''
    with NpmRegistryClient(transport=httpx.MockTransport(handler)) as client:
        assert client.read_version("../alpha", "1.2.3").status == "INELIGIBLE"
        assert client.read_version("alpha", "latest").status == "INELIGIBLE"
        manifest = analyze_npm(b'{"dependencies":{"alpha":"1.2.3"}}', registry=client)
        limited = analyze_npm(None, lock, registry=client)
    assert manifest.inventory.dependencies[0].metadata_status == "INELIGIBLE"
    assert any(item.code == "REGISTRY_REQUEST_LIMIT" for item in limited.diagnostics)
