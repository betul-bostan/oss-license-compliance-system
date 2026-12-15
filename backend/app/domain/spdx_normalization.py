"""Normalize declarations without translating them into license decisions."""

from dataclasses import dataclass
import re
from typing import Literal

from app.domain.spdx_catalog import MAPPING_VERSION, NAME_CANDIDATES, SPDX_LIST_VERSION
from app.domain.spdx_parser import ExpressionError, Node, Profile, SpdxLimits, parse_expression

LicenseStatus = Literal["MISSING", "AMBIGUOUS", "INVALID", "UNSUPPORTED", "REDACTED", "NORMALIZED"]
SPECIAL_MISSING = {"NONE", "NOASSERTION", "UNLICENSED"}
AMBIGUOUS_NAMES = {"bsd license", "gnu gpl", "gpl", "lgpl", "agpl"}
SENSITIVE = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|https?://[^\s:/@]+:[^\s/@]+@"
    r"|\b(?:token|password|api[_-]?key|secret)\s*[:=]\s*\S+",
    re.IGNORECASE,
)
NON_CATALOG = {
    "UNKNOWN_LICENSE_ID", "UNKNOWN_EXCEPTION_ID", "LICENSE_REF_UNRESOLVED", "ADDITION_REF_UNRESOLVED",
}


@dataclass(frozen=True, slots=True)
class NormalizedLicense:
    raw_declaration: str | None
    status: LicenseStatus
    reason_code: str | None = None
    normalized_expression: str | None = None
    expression_tree: Node | None = None
    candidate_id: str | None = None
    error_position: int | None = None
    in_spdx_list: bool | None = None
    list_version: str = SPDX_LIST_VERSION


def normalize_license(
    raw: str | None, *, full_text: bool = False, redacted: bool = False,
    profile: Profile = "SPDX-3.0.1", limits: SpdxLimits = SpdxLimits(),
) -> NormalizedLicense:
    if redacted or (raw is not None and SENSITIVE.search(raw)):
        return NormalizedLicense(None, "REDACTED", "SENSITIVE_DECLARATION")
    if raw is None:
        return NormalizedLicense(None, "MISSING", "NO_DECLARATION")
    if full_text:
        return NormalizedLicense(raw, "UNSUPPORTED", "FULL_TEXT_MATCH_NOT_PERFORMED")
    if len(raw) > limits.max_length:
        return NormalizedLicense(raw, "INVALID", "EXPRESSION_LENGTH_LIMIT", error_position=limits.max_length)
    value = raw.strip()
    if not value:
        return NormalizedLicense(raw, "MISSING", "EMPTY_DECLARATION")
    if value.upper() in SPECIAL_MISSING:
        return NormalizedLicense(raw, "MISSING", f"DECLARED_{value.upper()}")
    candidate = NAME_CANDIDATES.get(value.casefold())
    if candidate is not None:
        return NormalizedLicense(raw, "AMBIGUOUS", "NAME_MATCH_CANDIDATE", candidate_id=candidate)
    if value.casefold() in AMBIGUOUS_NAMES:
        return NormalizedLicense(raw, "AMBIGUOUS", "LICENSE_FAMILY_ONLY")
    if value.casefold().startswith("see license in "):
        return NormalizedLicense(raw, "UNSUPPORTED", "EXTERNAL_LICENSE_TEXT")
    try:
        parsed = parse_expression(raw, profile=profile, limits=limits)
    except ExpressionError as error:
        return NormalizedLicense(raw, "INVALID", error.code, error_position=error.position)

    tree = {
        "profile": profile,
        "method": "SPDX_EXPRESSION",
        "root": parsed.root,
    }
    if parsed.legacy_aliases:
        tree["method"] = "LEGACY_ID_MAPPING"
        tree["mappingVersion"] = MAPPING_VERSION
        tree["legacyAliases"] = [
            {"original": original, "replacement": replacement}
            for original, replacement in parsed.legacy_aliases
        ]

    if parsed.issues:
        out_of_list = next((issue for issue in parsed.issues if issue in NON_CATALOG), None)
        return NormalizedLicense(
            raw, "UNSUPPORTED", out_of_list or parsed.issues[0],
            normalized_expression=parsed.expression if out_of_list is None else None,
            expression_tree=tree, in_spdx_list=out_of_list is None,
        )
    return NormalizedLicense(
        raw, "NORMALIZED", normalized_expression=parsed.expression,
        expression_tree=tree, in_spdx_list=True,
    )
