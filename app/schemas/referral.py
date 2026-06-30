from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ReferralBase(BaseModel):
    patient_id: UUID


class ReferralCreate(ReferralBase):
    pass


class ReferralUpdate(BaseModel):
    patient_id: UUID | None = None


class ReferralRead(ReferralBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)