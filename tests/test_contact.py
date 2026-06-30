import pytest


@pytest.mark.asyncio
async def test_create_contact(client):
    response = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "Test",
            "last_name": "User",
            "email": "test.user@example.com",
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["first_name"] == "Test"
    assert data["last_name"] == "User"
    assert data["email"] == "test.user@example.com"
    assert "id" in data
    assert "contact_profile_id" in data


@pytest.mark.asyncio
async def test_create_duplicate_contact_returns_409(client):
    payload = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "duplicate@test.com",
    }

    first = await client.post(
        "/api/v1/contacts",
        json=payload,
    )

    assert first.status_code == 201

    second = await client.post(
        "/api/v1/contacts",
        json=payload,
    )

    assert second.status_code == 409


@pytest.mark.asyncio
async def test_create_contact_invalid_email(client):
    response = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "email": "not-an-email",
        },
    )

    assert response.status_code == 422