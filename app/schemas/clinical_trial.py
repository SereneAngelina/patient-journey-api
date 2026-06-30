from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ClinicalTrialBase(BaseModel):
    referral_id: UUID
    trial_id: str | None = None
    eligible: bool | None = None
    ineligible_reason: str | None = None
    ct_referral_date: date | None = None
    ct_outcome: str | None = None


class ClinicalTrialCreate(ClinicalTrialBase):
    pass


class ClinicalTrialUpdate(BaseModel):
    trial_id: str | None = None
    eligible: bool | None = None
    ineligible_reason: str | None = None
    ct_referral_date: date | None = None
    ct_outcome: str | None = None


class ClinicalTrialRead(ClinicalTrialBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)