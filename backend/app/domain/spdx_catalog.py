"""Load the SPDX identifier and exception tables pinned for this analysis."""

from dataclasses import dataclass
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping

SPDX_LIST_VERSION = "3.29.0"
DATA_DIRECTORY = Path(__file__).with_name("spdx_data")

# DES-008 scope is a design input. Actual knowledge entries are resolved separately.
PLANNED_KNOWLEDGE_IDS = frozenset({
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "LGPL-2.1-only",
    "LGPL-3.0-only", "MPL-2.0", "EPL-2.0", "GPL-2.0-only", "GPL-3.0-only", "AGPL-3.0-only",
})
MAPPING_VERSION = "DES-007/1"
NAME_CANDIDATES = MappingProxyType({
    "apache license, version 2.0": "Apache-2.0",
    "apache license 2.0": "Apache-2.0",
    "mit license": "MIT",
})
LEGACY_ALIASES = MappingProxyType({
    "gpl-2.0": "GPL-2.0-only",
    "gpl-2.0+": "GPL-2.0-or-later",
})


@dataclass(frozen=True, slots=True)
class Entry:
    identifier: str
    deprecated: bool


@dataclass(frozen=True, slots=True)
class Catalog:
    licenses: Mapping[str, Entry]
    exceptions: Mapping[str, Entry]


def _entries(kind: str, id_field: str, expected_hash: str) -> Mapping[str, Entry]:
    data = (DATA_DIRECTORY / f"{kind}.json").read_bytes()
    if sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"SPDX {kind} data failed its SHA-256 check")
    doc = json.loads(data)
    if doc["licenseListVersion"] != SPDX_LIST_VERSION:
        raise ValueError(f"Unexpected SPDX {kind} data version")
    entries = {
        record[id_field].lower(): Entry(record[id_field], record["isDeprecatedLicenseId"])
        for record in doc[kind]
    }
    if len(entries) != len(doc[kind]):
        raise ValueError(f"Duplicate SPDX {kind} identifiers")
    return MappingProxyType(entries)


@cache
def load_catalog() -> Catalog:
    source = json.loads((DATA_DIRECTORY / "sources.json").read_bytes())
    if source["release"] != f"v{SPDX_LIST_VERSION}":
        raise ValueError("Unexpected SPDX source release")
    files = source["files"]
    return Catalog(
        _entries("licenses", "licenseId", files["licenses.json"]["sha256"]),
        _entries("exceptions", "licenseExceptionId", files["exceptions.json"]["sha256"]),
    )
