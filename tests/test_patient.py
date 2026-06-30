import pytest


@pytest.mark.asyncio
async def test_full_patient_flow(client):
    medical_conditions = await client.get("/api/v1/medical-conditions")
    medical_condition_id = medical_conditions.json()[0]["id"]

    roles = await client.get("/api/v1/professional-roles")
    physician_role_id = roles.json()[0]["id"]

    hospital = await client.post(
        "/api/v1/hospitals",
        json={
            "name": "Test Hospital",
            "city": "Amsterdam",
        },
    )
    assert hospital.status_code in [201, 409]

    hospitals = await client.get("/api/v1/hospitals")
    hospital_id = hospitals.json()[0]["id"]

    physician_contact = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "Test",
            "last_name": "User",
            "email": "test.user2@example.com",
        },
    )
    physician_contact_id = physician_contact.json()["id"]

    professional = await client.post(
        "/api/v1/professionals",
        json={
            "contact_id": physician_contact_id,
            "hospital_id": hospital_id,
            "professional_role_id": physician_role_id,
            "job_title": "Consultant Physician",
            "specialization": "Neurology",
            "medical_license_number": "BIG-FLOW-001",
        },
    )
    assert professional.status_code == 201
    professional_id = professional.json()["id"]

    patient_contact = await client.post(
        "/api/v1/contacts",
        json={
            "first_name": "Test",
            "last_name": "Patient",
            "email": "test.patient.flow@example.com",
        },
    )
    patient_contact_id = patient_contact.json()["id"]

    booking = await client.post(
        "/api/v1/bookings",
        json={
            "contact_id": patient_contact_id,
            "medical_condition_id": medical_condition_id,
            "booking_date": "2026-07-01T10:00:00Z",
            "reminder_date": "2026-06-30T10:00:00Z",
            "no_show": False,
        },
    )
    assert booking.status_code == 201

    patient = await client.post(
        "/api/v1/patients",
        json={
            "contact_id": patient_contact_id,
            "medical_condition_id": medical_condition_id,
            "physician_id": professional_id,
            "first_contact_date": "2026-07-01",
            "initial_consult_date": "2026-07-02",
        },
    )
    assert patient.status_code == 201
    patient_id = patient.json()["id"]

    referral = await client.post(
        "/api/v1/referrals",
        json={"patient_id": patient_id},
    )
    assert referral.status_code == 201
    referral_id = referral.json()["id"]

    clinical_trial = await client.post(
        "/api/v1/clinical-trials",
        json={
            "referral_id": referral_id,
            "trial_id": "NCT01234567",
            "eligible": True,
            "ineligible_reason": None,
            "ct_referral_date": "2026-07-05",
            "ct_outcome": "Referred",
        },
    )
    assert clinical_trial.status_code == 201