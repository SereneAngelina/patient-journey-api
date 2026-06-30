# Patient Journey API

## Overview

This project is a redesign of the CRM data model described in the assignment. The objective was to normalize the data model, remove duplicated information, and model the patient journey as a linear workflow while exposing each entity through RESTful CRUD endpoints using FastAPI.

The solution is built using:

- FastAPI
- SQLAlchemy (Async)
- PostgreSQL
- Alembic
- Pydantic
- Pytest

---

# Solution Overview

The redesigned model follows the patient journey from the initial lead through treatment referral.

```
ContactProfile
      │
      ▼
   Contact
      │
      ▼
   Booking
      │
      ▼
    Patient
      │
      ▼
   Referral
   ├──────────────┐
   ▼              ▼
ClinicalTrial   ExpandedAccessProgram
                     │
                     ▼
                EAPDossier
```

Healthcare professionals are modeled independently:

```
ContactProfile
      │
      ▼
  Contact
      │
      ▼
  Professional
      │
      ▼
  ProfessionalRole
```

This separates identity information from business-specific information and 
removes the need for a single Contact record to represent multiple user types.

---


# Assignment Questions

## Question 1.1

### How would you redesign the data model?

The original CRM model mixes several concepts into a single record and duplicates information 
across multiple entities. This leads to many nullable columns, unclear ownership of data, and logic 
that depends on interpreting some data fields.

The redesign separates shared identity data from business-specific entities. 
Instead of one large, overloaded table, each concept is modeled explicitly: 
`ContactProfile` stores identity data, 
`Contact` represents the CRM entry record, 
`Booking` stores call history, 
`Patient` stores patient-specific data, and 
`Professional` stores professional-specific data.

### Major improvements

### 1. Separate identity from business data

A new ContactProfile entity stores shared personal information.

```
ContactProfile
---------------
First Name
Last Name
Email
```

A Contact simply represents an interaction with the CRM.


---

### 2. Separate patients and professionals

Instead of storing physicians, pharmacists and patients inside Contact, they become dedicated entities.

```
Contact
   ├── Patient
   └── Professional
```

---

### 3. Normalize Medical Conditions

The original model contains both:

- Option Set
- Lookup

for Medical Condition.

The redesign introduces

```
MedicalCondition
```

as a lookup table referenced by Booking and Patient.

---

### 4. Preserve Booking History

Booking information is moved into its own entity.

```
Contact
    │
    ├── Booking
    ├── Booking
    └── Booking
```

> A patient can have multiple calls with a PN.

---

### 5. Multiple Treatment Journeys

Patient is separated from Referral.

```
Patient
    │
    ├── Referral
    ├── Referral
    └── Referral
```

Each Referral can continue into

- Clinical Trial

or

- Expanded Access Program

This satisfies the requirement that one patient may participate in multiple treatment journeys.

---

## Question 1.2

## Migration Strategy

The migration would be done incrementally rather than replacing the CRM schema in one step.

First, the new normalized schema would be created alongside the existing CRM schema. This allows the old CRM to continue running while the new database is prepared.

Next, lookup data such as MedicalCondition and ProfessionalRole would be migrated first. The old medical condition option-set values and lookup values would be mapped into one MedicalCondition table.

After that, existing Contact records would be split into the new structure. Shared identity fields such as first name, last name, and email would be migrated into ContactProfile, while the CRM entry itself would become a Contact record.

Booking-related fields (booking_date, reminder_date, and no_show) that are currently stored on the CRM Contact record would be migrated into the new Booking table. This redesign removes booking-specific data from the Contact entity and allows a single contact to have multiple bookings, preserving the full history of Patient Navigator calls instead of overwriting a single set of booking fields.

Patient-specific fields would then be migrated into Patient. Professional-specific fields such as hospital, job title, specialization, and license number would be migrated into Professional.

Finally, CT and EAP information would be moved into Referral, ClinicalTrial, ExpandedAccessProgram, and EAPDossier.

During the migration, old CRM IDs would be mapped to new UUIDs so relationships can be preserved. 
After the data migration, record counts, foreign keys, medical condition mappings, and booking history would be validated. 
Once verified, the application could gradually switch reads and writes from the CRM model to the new database.
---

# API Design

The API follows a resource-oriented REST design.

Each model exposes its own CRUD endpoints.

Examples

```
/contacts
/patients
/bookings
/professionals
/hospitals
/referrals
/clinical-trials
/expanded-access-programs
/eap-dossiers
```

I intentionally avoided creating workflow endpoints such as

```
POST /patient-leads
POST /convert-contact
```

because workflow orchestration belongs to the frontend or an application service.

Each endpoint represents CRUD operations for a single resource, making the API easier to maintain and extend.

---

# Patient Journey

The expected workflow is

```
Landing Page

↓

Create Contact

↓

Book Call

↓

Patient Navigator Call

↓

Create Patient

↓

Create Referral

↓

Clinical Trial
        or
Expanded Access Program
```

---

# Assumptions

Assumptions
## Professionals share a common data model. 
I assumed that all healthcare professionals (e.g., physicians and pharmacists) share the same core attributes such as hospital, job title, specialization, and professional license number. Their profession is distinguished using the ProfessionalRole lookup table rather than separate entities.

## A professional is associated with a single hospital. 
I assumed that a professional works for one hospital at a time. Supporting multiple hospital affiliations would require an additional junction table (e.g., ProfessionalHospitalAssignment).

## One Contact represents one individual. 
A person is represented by a single Contact and may later become a Patient, a Professional, or both depending on the business process.

## Medical conditions are reference data. 
I assumed that medical conditions are managed centrally and selected from a predefined list rather than entered as free text.

## A patient has one primary physician. 
For simplicity, I assumed each patient is linked to a single primary physician. Supporting multiple physicians would require an additional relationship table.

## The frontend orchestrates the patient journey. 
The frontend determines when to create patients, referrals, and treatment records by calling the appropriate REST endpoints. The backend exposes resource-oriented CRUD APIs rather than workflow-specific endpoints.

## Lookup data will be filled by admin in the CMS. 
I assumed that lookup entities such as MedicalCondition and ProfessionalRole are managed by administrators through a CMS or administrative portal. For the purpose of this assignment, they are seeded during application startup to simplify local development and testing.

---

# Validation

Implemented validations include

- duplicate Medical Condition
- duplicate Hospital
- duplicate Contact email
- existing foreign keys
- reminder date cannot be after booking date
- initial consultation date cannot be before first contact date

Pydantic validates

- required fields
- email format
- UUID format
- date parsing

---

# Testing

Integration tests were added using

- pytest
- pytest-asyncio
- httpx AsyncClient

Tests cover

- Medical Conditions
- Contacts
- Hospitals
- Bookings
- Professionals
- Patients

The API endpoints are tested through HTTP requests to verify routing, validation, services and repositories.

---

# Running locally

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
alembic upgrade head
```

Seed lookup data

```bash
python seed.py
```

Start application

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://localhost:8000/docs
```

---

## Docker Support

The application is containerized and can be started using Docker Compose.

### Prerequisites

- Docker Desktop
- Docker Compose

### Start the application

```bash
docker compose up --build
```

The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

The application automatically:

- Starts PostgreSQL
- Applies Alembic migrations
- Seeds lookup data
- Starts the FastAPI application

---

# Design Decisions

The main design goals were

- normalized database design
- separation of concerns
- RESTful resource-oriented API
- preservation of historical data
- scalability
- maintainability

Rather than implementing workflow-specific endpoints, the backend exposes CRUD endpoints for each domain entity, 
allowing the frontend to orchestrate the patient journey while keeping the backend flexible for future integrations.