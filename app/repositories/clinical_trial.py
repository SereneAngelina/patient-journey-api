from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.clinical_trial import ClinicalTrial
from app.schemas.clinical_trial import ClinicalTrialCreate, ClinicalTrialUpdate


class ClinicalTrialRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: ClinicalTrialCreate) -> ClinicalTrial:
        clinical_trial = ClinicalTrial(**data.model_dump())
        self.db.add(clinical_trial)
        await self.db.flush()
        await self.db.refresh(clinical_trial)
        return clinical_trial

    async def get_by_id(self, clinical_trial_id: UUID) -> ClinicalTrial | None:
        result = await self.db.execute(
            select(ClinicalTrial).where(ClinicalTrial.id == clinical_trial_id)
        )
        return result.scalar_one_or_none()

    async def get_by_referral_id(self, referral_id: UUID) -> ClinicalTrial | None:
        result = await self.db.execute(
            select(ClinicalTrial).where(ClinicalTrial.referral_id == referral_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[ClinicalTrial]:
        result = await self.db.execute(select(ClinicalTrial))
        return list(result.scalars().all())

    async def update(
        self,
        clinical_trial: ClinicalTrial,
        data: ClinicalTrialUpdate,
    ) -> ClinicalTrial:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(clinical_trial, field, value)

        await self.db.flush()
        await self.db.refresh(clinical_trial)
        return clinical_trial

    async def delete(self, clinical_trial: ClinicalTrial) -> None:
        await self.db.delete(clinical_trial)
        await self.db.flush()