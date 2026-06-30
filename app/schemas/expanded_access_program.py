from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ExpandedAccessProgramBase(BaseModel):
    referral_id: UUID
    product: str
    eap_enrollment_date: date | None = None


class ExpandedAccessProgramCreate(ExpandedAccessProgramBase):
    pass


class ExpandedAccessProgramUpdate(BaseModel):
    product: str | None = None
    eap_enrollment_date: date | None = None


class ExpandedAccessProgramRead(ExpandedAccessProgramBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)