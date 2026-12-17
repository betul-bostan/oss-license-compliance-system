"""Offline TST-006 timings. Run from backend with PYTHONPATH=."""
import asyncio
from collections import defaultdict
from contextlib import contextmanager
import json
from math import ceil
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from time import perf_counter_ns
from unittest.mock import patch

import httpx

from app.application.rag_context import prepare_request, retrieve_passages
from app.infrastructure.sqlite_explanations import SqliteExplanationStore
from app.main import create_app
from app.presentation import analyses
from test_analysis_api import BASE
from test_explanations import OPTIONS

WARMUP, RUNS = 3, 30


def datasets():
    manifest = {"name": "small", "dependencies": {"sample": "1.0.0"}}
    packages = {"": manifest, "node_modules/sample": {"version": "1.0.0", "license": "MIT"}}
    yield "manifest", manifest, None
    for version in (2, 3):
        lock = {"lockfileVersion": version, "packages": packages}
        if version == 2:
            lock["dependencies"] = {"sample": {"version": "1.0.0"}}
        yield f"v{version}", manifest, lock
    root = Path(__file__).resolve().parents[2] / "frontend"
    yield "project", *(json.loads((root / f).read_bytes()) for f in ("package.json", "package-lock.json"))


async def measure(app, label, manifest, lock):
    samples = defaultdict(list)
    files = {"manifest": ("package.json", json.dumps(manifest)), "options": (None, json.dumps(OPTIONS))}
    if lock:
        files["lockfile"] = ("package-lock.json", json.dumps(lock))

    @contextmanager
    def timer(name):
        start = perf_counter_ns()
        yield
        if iteration >= 0:
            samples[name].append((perf_counter_ns() - start) / 1e6)

    original = analyses.save_analysis

    def save(*args, **kwargs):
        with timer("write"):
            return original(*args, **kwargs)

    db = app.state.database
    store = SqliteExplanationStore(db)
    transport = httpx.ASGITransport(app=app)
    with patch.object(analyses, "save_analysis", save):
        async with httpx.AsyncClient(transport=transport, base_url="http://test.invalid") as client:
            for iteration in range(-WARMUP, RUNS):
                with timer("post"):
                    response = await client.post(BASE, files=files)
                response.raise_for_status()
                summary = response.json()
                assert summary["inputMode"] == ("LOCKED" if lock else "MANIFEST_ONLY")
                url, key = response.headers["location"], summary["analysisId"]
                for name, route in [("detail", url), ("history", BASE + "?limit=10"), ("report", url + "/report")]:
                    with timer(name):
                        result = await client.get(route)
                    result.raise_for_status()
                assert len(result.json()["dependencies"]) == (82 if label == "project" else 1)
                with db.connect() as connection, timer("read"):
                    rows = connection.execute("SELECT * FROM dependencies WHERE analysis_id=?", (key,)).fetchall()
                assert len(rows) == len(result.json()["dependencies"])
                if lock:
                    with timer("context"), store.snapshot(key) as (snapshot, reader):
                        passages = retrieve_passages(reader, snapshot.knowledge_version, snapshot.section_ids)
                        prepare_request(passages, snapshot.duties, snapshot.technical_counts,
                                        context_limit=24000, output_tokens=4096)
                    assert len(passages) == (8 if label == "project" else 4)
    for name, values in samples.items():
        assert len(values) == RUNS
        values.sort()
        print(label, name, *(f"{values[ceil(p * RUNS) - 1]:.3f}" for p in (.50, .95)),
              "over_5s", sum(ms > 5000 for ms in values))


async def main():
    print("SQLite", sqlite3.sqlite_version)
    with TemporaryDirectory() as folder:
        app = create_app(Path(folder) / "measurement.sqlite")
        for dataset in datasets():
            await measure(app, *dataset)


if __name__ == "__main__":
    asyncio.run(main())
