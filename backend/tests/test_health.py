import asyncio

import httpx

from app.main import app


def test_health_is_separate_from_analysis_contract() -> None:
    async def request_health() -> httpx.Response:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test.invalid",
        ) as client:
            return await client.get("/health")

    response = asyncio.run(request_health())
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["content-type"] == "application/json"
    assert app.openapi()["openapi"] == "3.1.0"
    assert "/health" not in app.openapi()["paths"]
