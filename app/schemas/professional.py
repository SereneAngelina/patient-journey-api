from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProfessionalBase(BaseModel):
    contact_id: UUID
    hospital_id: UUID
    professional_role_id: UUID
    job_title: str
    specialization: str
    medical_license_number: str


class ProfessionalCreate(ProfessionalBase):
    pass


class ProfessionalUpdate(BaseModel):
    hospital_id: UUID | None = None
    professional_role_id: UUID | None = None
    job_title: str | None = None
    specialization: str | None = None
    medical_license_number: str | None = None


class ProfessionalRead(ProfessionalBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)