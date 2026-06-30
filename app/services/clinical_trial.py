from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.clinical_trial import ClinicalTrialRepository
from app.repositories.referral import ReferralRepository
from app.schemas.clinical_trial import ClinicalTrialCreate, ClinicalTrialUpdate


class ClinicalTrialService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.clinical_trial_repository = ClinicalTrialRepository(db)
        self.referral_repository = ReferralRepository(db)

    async def create(self, data: ClinicalTrialCreate):
        referral = await self.referral_repository.get_by_id(data.referral_id)

        if not referral:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Referral not found",
            )

        existing = await self.clinical_trial_repository.get_by_referral_id(
            data.referral_id
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Clinical trial already exists for this referral",
            )

        try:
            clinical_trial = await self.clinical_trial_repository.create(data)
            await self.db.commit()
            return clinical_trial
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.clinical_trial_repository.get_all()

    async def get_by_id(self, clinical_trial_id: UUID):
        clinical_trial = await self.clinical_trial_repository.get_by_id(
            clinical_trial_id
        )

        if not clinical_trial:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Clinical trial not found",
            )

        return clinical_trial

    async def update(
        self,
        clinical_trial_id: UUID,
        data: ClinicalTrialUpdate,
    ):
        clinical_trial = await self.get_by_id(clinical_trial_id)

        try:
            clinical_trial = await self.clinical_trial_repository.update(
                clinical_trial,
                data,
            )
            await self.db.commit()
            return clinical_trial
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, clinical_trial_id: UUID) -> None:
        clinical_trial = await self.get_by_id(clinical_trial_id)

        try:
            await self.clinical_trial_repository.delete(clinical_trial)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise