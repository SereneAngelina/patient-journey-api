from uuid import UUID

from pydantic import BaseModel, ConfigDict


class HospitalBase(BaseModel):
    name: str
    city: str


class HospitalCreate(HospitalBase):
    pass


class HospitalUpdate(BaseModel):
    name: str | None = None
    city: str | None = None


class HospitalRead(HospitalBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)