from app.domain.spdx_catalog import (
    LEGACY_ALIASES, NAME_CANDIDATES, PLANNED_KNOWLEDGE_IDS, SPDX_LIST_VERSION, load_catalog,
)


def test_pinned_list_and_exception_data_pass_integrity_checks() -> None:
    catalog = load_catalog()
    assert SPDX_LIST_VERSION == "3.29.0"
    assert len(catalog.licenses) == 740
    assert len(catalog.exceptions) == 86
    assert catalog.licenses["mit"].identifier == "MIT"
    assert catalog.exceptions["linux-syscall-note"].identifier == "Linux-syscall-note"
    assert all(catalog.licenses[item].deprecated for item in LEGACY_ALIASES)
    assert all(not catalog.licenses[item.lower()].deprecated for item in LEGACY_ALIASES.values())
    assert all(item.lower() in catalog.licenses for item in NAME_CANDIDATES.values())


def test_catalog_membership_does_not_imply_knowledge_base_scope() -> None:
    assert len(PLANNED_KNOWLEDGE_IDS) == 12
    assert "cddl-1.0" in load_catalog().licenses
    assert "CDDL-1.0" not in PLANNED_KNOWLEDGE_IDS
