import pytest


@pytest.mark.asyncio
async def test_create_hospital(client):
    response = await client.post(
        "/api/v1/hospitals",
        json={"name": "Amsterdam UMC", "city": "Amsterdam"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Amsterdam UMC"
    assert data["city"] == "Amsterdam"


@pytest.mark.asyncio
async def test_create_duplicate_hospital_returns_409(client):
    payload = {"name": "Duplicate Hospital", "city": "Rotterdam"}

    first = await client.post("/api/v1/hospitals", json=payload)
    assert first.status_code == 201

    second = await client.post("/api/v1/hospitals", json=payload)
    assert second.status_code == 409