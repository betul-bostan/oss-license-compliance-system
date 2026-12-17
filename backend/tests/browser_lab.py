"""Loopback only. Seed genuine decisions with facts outside the public form."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import uvicorn

from app.application.analyze_npm import analyze_npm
from app.domain.decision_models import Fulfillment
from app.main import create_app
from app.presentation import analyses as api
from test_analysis_api import upload
from test_explanations import MockProvider, OPTIONS, profile


class ScriptedProvider(MockProvider):
    def explain(self, query):
        self.action = ("verified", "invented", "outage")[min(len(self.sent), 2)]
        return super().explain(query)


def seed(app):
    for i in range(11):
        assert upload(app, manifest={"name": f"history-{i}"}).status_code == 201
    packages = {"": {"dependencies": {}}}
    for name, license_id in (("approved", "MIT"), ("restricted", "GPL-2.0-only"), ("missing", None)):
        packages[""]["dependencies"][name] = "1.0.0"
        item = packages["node_modules/" + name] = {"version": "1.0.0"}
        if license_id:
            item["license"] = license_id
    data = analyze_npm(None, json.dumps({"lockfileVersion": 3, "packages": packages}).encode())
    rules = api.RAG_RULES
    with app.state.database.connect() as db:
        args = (data, "GPL-3.0-only", {"integration": "COMBINED", "distribution": ("DISTRIBUTED",),
                "distribution_form": "SOURCE", "separate_permission": False},
                api.CompatibilityEngine(api.SqliteKnowledgeReader(db), rules), api.EXAMPLE_POLICY)
        prior = api.assess_analysis(*args, policy_scope=api.EXAMPLE_SCOPE)
        proofs = {entry.node_key: tuple(Fulfillment(d.action, d.section_id, "fixture-proof", True)
                                       for d in entry.technical.obligations) for entry in prior}
        decisions = api.assess_analysis(*args, policy_scope=api.EXAMPLE_SCOPE, proofs=proofs)
        assert {row.policy.status for row in decisions} == {"ALLOW", "DENY", "REVIEW"}
        key = api.save_analysis(db, data, decisions, api.AnalysisOptions.model_validate(OPTIONS).usageContext.model_dump(),
                                knowledge_version=rules.knowledge_version, rule_version=rules.rule_set_version,
                                policy_version=api.EXAMPLE_POLICY.policy_version, duration_ms=0)
        print("Policy fixture:", key, flush=True)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        app = create_app(Path(folder) / "lab.sqlite", explanation_profile=profile(ScriptedProvider()))
        seed(app)
        uvicorn.run(app, host="127.0.0.1", port=8019, access_log=False)
