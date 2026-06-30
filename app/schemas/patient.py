from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PatientBase(BaseModel):
    contact_id: UUID
    medical_condition_id: UUID
    physician_id: UUID
    first_contact_date: date | None = None
    initial_consult_date: date | None = None


class PatientCreate(PatientBase):
    pass


class PatientUpdate(BaseModel):
    medical_condition_id: UUID | None = None
    physician_id: UUID | None = None
    first_contact_date: date | None = None
    initial_consult_date: date | None = None


class PatientRead(PatientBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)