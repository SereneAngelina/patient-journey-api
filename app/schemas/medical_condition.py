# app/schemas/medical_condition.py

from uuid import UUID

from pydantic import BaseModel, ConfigDict


class MedicalConditionBase(BaseModel):
    name: str
    abbreviation: str | None = None


class MedicalConditionCreate(MedicalConditionBase):
    pass


class MedicalConditionUpdate(BaseModel):
    name: str | None = None
    abbreviation: str | None = None


class MedicalConditionRead(MedicalConditionBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)