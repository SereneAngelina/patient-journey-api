import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_medical_conditions(client):
    response = await client.get("/api/v1/medical-conditions")

    assert response.status_code == 200
    assert isinstance(response.json(), list)



@pytest.mark.asyncio
async def test_create_duplicate_medical_condition_returns_409(
    client: AsyncClient,
):
    payload = {
        "name": "Test Condition",
        "abbreviation": "TC",
    }

    first_response = await client.post(
        "/api/v1/medical-conditions",
        json=payload,
    )

    assert first_response.status_code == 201

    second_response = await client.post(
        "/api/v1/medical-conditions",
        json=payload,
    )

    assert second_response.status_code == 409
    assert second_response.json() == {
        "detail": "Medical condition already exists."
    }