CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY NOT NULL, display_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS analyses (
    id TEXT PRIMARY KEY NOT NULL, project_id TEXT NOT NULL REFERENCES projects(id),
    created_at TEXT NOT NULL, root_name TEXT,
    input_mode TEXT NOT NULL CHECK(input_mode IN ('LOCKED','LOCK_ONLY','MANIFEST_ONLY','INPUT_CONFLICT')),
    completeness TEXT NOT NULL CHECK(completeness IN ('AVAILABLE','PARTIAL','CONFLICT')),
    lockfile_version INTEGER CHECK(lockfile_version IN (2,3)),
    file_statuses TEXT NOT NULL, usage_context TEXT NOT NULL, diagnostics TEXT NOT NULL,
    spdx_list_version TEXT NOT NULL, knowledge_version TEXT NOT NULL, rule_set_version TEXT NOT NULL,
    policy_version TEXT NOT NULL, core_duration_ms INTEGER NOT NULL CHECK(core_duration_ms >= 0),
    CHECK ((input_mode IN ('LOCKED','LOCK_ONLY')) = (lockfile_version IS NOT NULL))
);
CREATE INDEX IF NOT EXISTS analyses_history ON analyses(project_id, created_at DESC, id DESC);
CREATE TABLE IF NOT EXISTS dependencies (
    id TEXT PRIMARY KEY NOT NULL, analysis_id TEXT NOT NULL REFERENCES analyses(id),
    node_key TEXT NOT NULL, name TEXT NOT NULL, location TEXT, resolved_version TEXT,
    source_kind TEXT NOT NULL CHECK(source_kind IN ('PUBLIC_NPM','PRIVATE_REGISTRY','GIT','LOCAL_PATH','WORKSPACE','OTHER_UNSUPPORTED','UNKNOWN')),
    role TEXT NOT NULL CHECK(role IN ('DIRECT','TRANSITIVE','UNKNOWN')), flags TEXT NOT NULL,
    metadata_status TEXT NOT NULL CHECK(metadata_status IN
       ('NOT_REQUESTED','INELIGIBLE','FOUND','NOT_FOUND','NO_LICENSE','UNAVAILABLE','RESPONSE_MISMATCH')),
    UNIQUE(analysis_id, id), UNIQUE(analysis_id, node_key)
);
CREATE TABLE IF NOT EXISTS dependency_edges (
    id TEXT PRIMARY KEY NOT NULL, analysis_id TEXT NOT NULL REFERENCES analyses(id),
    parent_dependency_id TEXT, target_dependency_id TEXT, requested_name TEXT NOT NULL,
    declared_spec TEXT, kind TEXT NOT NULL CHECK(kind IN ('RUNTIME','DEV','OPTIONAL','PEER')),
    status TEXT NOT NULL CHECK(status IN ('CONFIRMED','DECLARED_ONLY','UNRESOLVED')), reason_code TEXT,
    FOREIGN KEY(analysis_id, parent_dependency_id) REFERENCES dependencies(analysis_id, id),
    FOREIGN KEY(analysis_id, target_dependency_id) REFERENCES dependencies(analysis_id, id),
    CHECK ((status = 'UNRESOLVED' AND target_dependency_id IS NULL AND reason_code IS NOT NULL)
        OR (status != 'UNRESOLVED' AND target_dependency_id IS NOT NULL))
);
CREATE UNIQUE INDEX IF NOT EXISTS edge_root_unique
    ON dependency_edges(analysis_id, requested_name, kind) WHERE parent_dependency_id IS NULL;
CREATE UNIQUE INDEX IF NOT EXISTS edge_parent_unique
    ON dependency_edges(analysis_id, parent_dependency_id, requested_name, kind) WHERE parent_dependency_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS edge_target ON dependency_edges(analysis_id, target_dependency_id);
CREATE TABLE IF NOT EXISTS license_evidence (
    id TEXT PRIMARY KEY NOT NULL, dependency_id TEXT NOT NULL REFERENCES dependencies(id),
    source_kind TEXT NOT NULL CHECK(source_kind IN ('MANIFEST','LOCKFILE','REGISTRY')),
    source_ref TEXT NOT NULL, observed_version TEXT, observed_at TEXT NOT NULL, raw_declaration TEXT,
    normalized_expression TEXT, expression_tree TEXT,
    status TEXT NOT NULL CHECK(status IN ('NORMALIZED','MISSING','AMBIGUOUS','INVALID','UNSUPPORTED','REDACTED')),
    reason_code TEXT, CHECK(source_kind != 'REGISTRY' OR observed_version IS NOT NULL),
    CHECK(status != 'REDACTED' OR raw_declaration IS NULL)
);
CREATE INDEX IF NOT EXISTS evidence_dependency ON license_evidence(dependency_id, observed_at, id);
CREATE TABLE IF NOT EXISTS compatibility_results (
    id TEXT PRIMARY KEY NOT NULL, dependency_id TEXT NOT NULL UNIQUE REFERENCES dependencies(id),
    status TEXT NOT NULL CHECK(status IN ('COMPATIBLE','CONDITIONAL','INCOMPATIBLE','UNKNOWN')),
    rule_set_version TEXT NOT NULL, rules TEXT NOT NULL, rationale TEXT NOT NULL, evidence_ids TEXT NOT NULL,
    source_section_ids TEXT NOT NULL, obligations TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS policy_decisions (
    id TEXT PRIMARY KEY NOT NULL, compatibility_result_id TEXT NOT NULL UNIQUE REFERENCES compatibility_results(id),
    status TEXT NOT NULL CHECK(status IN ('ALLOW','DENY','REVIEW')), policy_version TEXT NOT NULL,
    rule_ids TEXT NOT NULL, rationale TEXT NOT NULL, basis TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS reports (
    id TEXT PRIMARY KEY NOT NULL, analysis_id TEXT NOT NULL UNIQUE REFERENCES analyses(id),
    schema_version TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ai_attempts (
    id TEXT PRIMARY KEY NOT NULL, analysis_id TEXT NOT NULL REFERENCES analyses(id),
    requested_at TEXT NOT NULL, finished_at TEXT,
    status TEXT NOT NULL CHECK(status IN ('PENDING','SUCCEEDED','BLOCKED','UNAVAILABLE','REJECTED')),
    reason_code TEXT, provider TEXT, model_id TEXT, model_revision TEXT, schema_version TEXT NOT NULL,
    currency TEXT, tariff_ref TEXT, reserved_cost_micros INTEGER CHECK(reserved_cost_micros >= 0),
    actual_cost_micros INTEGER CHECK(actual_cost_micros >= 0), input_tokens INTEGER CHECK(input_tokens >= 0),
    output_tokens INTEGER CHECK(output_tokens >= 0), latency_ms INTEGER CHECK(latency_ms >= 0), safe_payload TEXT,
    CHECK ((status = 'PENDING') = (finished_at IS NULL)),
    CHECK ((status = 'SUCCEEDED') = (safe_payload IS NOT NULL)),
    CHECK (status != 'SUCCEEDED' OR (provider IS NOT NULL AND model_id IS NOT NULL)),
    CHECK (reserved_cost_micros IS NULL OR (currency IS NOT NULL AND tariff_ref IS NOT NULL))
);
CREATE UNIQUE INDEX IF NOT EXISTS ai_one_pending ON ai_attempts(analysis_id) WHERE status = 'PENDING';
CREATE INDEX IF NOT EXISTS ai_latest ON ai_attempts(analysis_id, requested_at DESC, id DESC);
CREATE INDEX IF NOT EXISTS ai_budget ON ai_attempts(currency, requested_at, status);
CREATE TABLE IF NOT EXISTS ai_citations (
    attempt_id TEXT NOT NULL REFERENCES ai_attempts(id),
    claim_index INTEGER NOT NULL CHECK(claim_index >= 0),
    section_id TEXT NOT NULL REFERENCES license_sections(id),
    PRIMARY KEY(attempt_id, claim_index, section_id)
);
