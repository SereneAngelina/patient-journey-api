from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.patient import PatientRepository
from app.repositories.referral import ReferralRepository
from app.schemas.referral import ReferralCreate, ReferralUpdate


class ReferralService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.referral_repository = ReferralRepository(db)
        self.patient_repository = PatientRepository(db)

    async def create(self, data: ReferralCreate):
        patient = await self.patient_repository.get_by_id(data.patient_id)

        if not patient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Patient not found",
            )

        try:
            referral = await self.referral_repository.create(data)
            await self.db.commit()
            return referral
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.referral_repository.get_all()

    async def get_by_id(self, referral_id: UUID):
        referral = await self.referral_repository.get_by_id(referral_id)

        if not referral:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Referral not found",
            )

        return referral

    async def update(self, referral_id: UUID, data: ReferralUpdate):
        referral = await self.get_by_id(referral_id)

        if data.patient_id:
            patient = await self.patient_repository.get_by_id(data.patient_id)

            if not patient:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Patient not found",
                )

        try:
            referral = await self.referral_repository.update(referral, data)
            await self.db.commit()
            return referral
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, referral_id: UUID) -> None:
        referral = await self.get_by_id(referral_id)

        try:
            await self.referral_repository.delete(referral)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise