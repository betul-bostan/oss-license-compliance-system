"""TST-005: independent wire shape checks and source-boundary regressions."""

import json
from uuid import UUID

import pytest

from app.application.rag_context import ExplanationGate, retrieve_passages
from app.domain.knowledge import KnowledgeError, SectionKey
from app.infrastructure.sqlite_explanations import SqliteExplanationStore
from test_analysis_api import request
from test_explanations import profile, saved


def schema_v1(raw, *, published):
    """Audit serialized DES-011 candidates or API-207 payloads without production validators."""
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    def text(value):
        return isinstance(value, str) and bool(value.strip())

    def fields(obj, names):
        return isinstance(obj, dict) and set(obj) == set(names.split())

    def array(value):
        return isinstance(value, list) and 1 <= len(value) <= 16

    if not isinstance(raw, str) or (not published and len(raw.encode()) > 128 * 1024):
        return False
    try:
        data = json.loads(raw, object_pairs_hook=unique)
        if not fields(data, "text claims") or not text(data["text"]) or not array(data["claims"]):
            return False
        key = "citations" if published else "sectionIds"
        for claim in data["claims"]:
            if not fields(claim, "text " + key) or not text(claim["text"]) or not array(claim[key]):
                return False
            seen = set()
            for ref in claim[key]:
                if published:
                    if not fields(ref, "sectionId spdxId documentVersion sectionKey officialUrl"):
                        return False
                    if not all(map(text, ref.values())) or not ref["officialUrl"].startswith("https://"):
                        return False
                    ref = ref["sectionId"]
                if not text(ref) or str(UUID(ref)) != ref or ref in seen:
                    return False
                seen.add(ref)
        return True
    except (ValueError, RecursionError):
        return False


def test_independent_audit_handles_candidate_and_published_objects(tmp_path):
    app, url = saved(tmp_path, profile())
    result = request(url + "/explanations", "POST", app).json()
    assert result["status"] == "SUCCEEDED"
    payload = result["explanation"]
    assert schema_v1(json.dumps(payload), published=True)
    claim = payload["claims"][0]
    key = claim["citations"][0]["sectionId"]
    candidate = {"text": "example", "claims": [{"text": "example", "sectionIds": [key]}]}
    assert schema_v1(json.dumps(candidate), published=False)
    for ids in ([], [key, key], ["bad"], [None]):
        candidate["claims"][0]["sectionIds"] = ids
        assert not schema_v1(json.dumps(candidate), published=False)
    del claim["citations"][0]["documentVersion"]
    assert not schema_v1(json.dumps(payload), published=True)
    candidate["claims"][0]["sectionIds"] = [key]
    valid = json.dumps(candidate)
    assert not schema_v1('{"text":"duplicate",' + valid[1:], published=False)
    assert not schema_v1(valid + " " * 131072, published=False)
    assert not schema_v1(json.dumps({**candidate, "policy": "ALLOW"}), published=False)


def test_rag_resolves_required_clauses_and_exception_without_version_fallback(tmp_path):
    app, url = saved(tmp_path, profile())
    store = SqliteExplanationStore(app.state.database)
    with store.snapshot(url.split("/")[-1]) as (snapshot, reader):
        version = snapshot.knowledge_version
        clause = SectionKey("GPL-3.0-only", "3.0", "6")
        note = SectionKey("Linux-syscall-note", "unversioned-v3.29.0", "note")
        ids = [reader.read_section(version, key).section_id for key in (clause, note, clause)]
        passages = retrieve_passages(reader, version, ids)
        assert len(passages) == 4
        assert {p.key for p in passages} == {clause, note, SectionKey("GPL-3.0-only", "3.0", "4"),
                                            SectionKey("GPL-3.0-only", "3.0", "5")}
        with pytest.raises(KnowledgeError):
            reader.read_section(version, SectionKey("GPL-3.0-only", "2.0", "6"))
        with pytest.raises(ExplanationGate, match="SOURCE_UNAVAILABLE"):
            retrieve_passages(reader, version, [*ids, "00000000-0000-0000-0000-000000000001"])
