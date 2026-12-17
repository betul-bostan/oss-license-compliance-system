"""Exercise a small public license sample through the local API, with explicit free-tier consent."""

import asyncio
import json
from pathlib import Path

import httpx

from app.application.llm_port import ProviderError
from app.infrastructure.provider_configuration import gemini_profile
from app.main import create_app


async def check() -> bool:
    try:
        config = gemini_profile()
    except ProviderError as error:
        print("BLOCKED", error.code)
        return False
    path = Path(__file__).resolve().parents[1] / ".data" / "gemini-check.sqlite3"
    app = create_app(path, explanation_profile=config)
    lock = {"lockfileVersion": 3, "packages": {
        "": {"dependencies": {"sample": "1.0.0"}},
        "node_modules/sample": {"version": "1.0.0", "license": "MIT"},
    }}
    options = {"registryEnrichment": False, "usageContext": {
        "targetLicenseExpression": "GPL-3.0-only", "integration": "COMBINED", "distribution": ["DISTRIBUTED"],
    }}
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://local.test") as client:
        created = await client.post("/api/v1/analyses", files={
            "lockfile": ("package-lock.json", json.dumps(lock)), "options": (None, json.dumps(options)),
        })
        url = created.raise_for_status().headers["location"]
        before = (await client.get(url + "/report")).raise_for_status().json()
        result = (await client.post(url + "/explanations")).raise_for_status().json()
        after = (await client.get(url + "/report")).raise_for_status().json()
    if (before["dependencies"] != after["dependencies"] or before["policyDecisions"] != after["policyDecisions"]
            or result != after["explanation"]):
        print("INTEGRITY_ERROR")
        return False
    print(result["status"], result["reasonCode"] or "", created.json()["analysisId"])
    if result["status"] != "SUCCEEDED":
        return False
    print(json.dumps(result["explanation"], ensure_ascii=False, indent=2))
    return True


if __name__ == "__main__":
    raise SystemExit(0 if asyncio.run(check()) else 1)
