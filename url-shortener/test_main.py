import pytest
import pytest_asyncio 
from httpx import AsyncClient, ASGITransport
from main import app
from database import engine, Base
import models

@pytest_asyncio.fixture(scope="session", autouse = True)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

@pytest_asyncio.fixture()
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

@pytest.mark.asyncio
async def test_create_link(client: AsyncClient):
    response = await client.post(
        "/links",
        json={"original_url": "https://www.example.com/very/long/link"}
    )
    assert response.status_code == 200
    assert "short_url" in response.json()

@pytest.mark.asyncio
async def test_redirect(client: AsyncClient):
    response = await client.post(
        "/links",
        json = {"original_url": "https://www.example.com/very/long/link"}
    )
    short_url = response.json()["short_url"]
    response = await client.get(f"/{short_url}")
    assert response.status_code == 307
    assert response.headers["Location"] == "https://www.example.com/very/long/link"

@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
