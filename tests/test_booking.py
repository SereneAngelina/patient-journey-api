import pytest


@pytest.mark.asyncio
async def test_create_booking(client):
    conditions_response = await client.get("/api/v1/medical-conditions")
    medical_condition_id = conditions_response.json()[0]["id"]

    contact_response = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "Booking",
            "last_name": "User",
            "email": "booking.user@example.com",
        },
    )
    contact_id = contact_response.json()["id"]

    response = await client.post(
        "/api/v1/bookings",
        json={
            "contact_id": contact_id,
            "medical_condition_id": medical_condition_id,
            "booking_date": "2026-07-01T10:00:00Z",
            "reminder_date": "2026-06-30T10:00:00Z",
            "no_show": False,
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["contact_id"] == contact_id
    assert data["medical_condition_id"] == medical_condition_id
    assert data["no_show"] is False


@pytest.mark.asyncio
async def test_create_booking_invalid_booking_date_returns_422(client):
    condition_response = await client.get("/api/v1/medical-conditions")
    medical_condition_id = condition_response.json()[0]["id"]

    contact_response = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "Invalid",
            "last_name": "Booking",
            "email": "invalid@test.com",
        },
    )
    contact_id = contact_response.json()["id"]

    response = await client.post(
        "/api/v1/bookings",
        json={
            "contact_id": contact_id,
            "medical_condition_id": medical_condition_id,
            "booking_date": "booking",
            "reminder_date": "2026-07-02T10:00:00Z",
            "no_show": False,
        },
    )

    assert response.status_code == 422