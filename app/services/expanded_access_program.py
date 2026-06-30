from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.expanded_access_program import ExpandedAccessProgramRepository
from app.repositories.referral import ReferralRepository
from app.schemas.expanded_access_program import (
    ExpandedAccessProgramCreate,
    ExpandedAccessProgramUpdate,
)


class ExpandedAccessProgramService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.eap_repository = ExpandedAccessProgramRepository(db)
        self.referral_repository = ReferralRepository(db)

    async def create(self, data: ExpandedAccessProgramCreate):
        referral = await self.referral_repository.get_by_id(data.referral_id)

        if not referral:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Referral not found",
            )

        existing = await self.eap_repository.get_by_referral_id(data.referral_id)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Expanded access program already exists for this referral",
            )

        try:
            eap = await self.eap_repository.create(data)
            await self.db.commit()
            return eap
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.eap_repository.get_all()

    async def get_by_id(self, eap_id: UUID):
        eap = await self.eap_repository.get_by_id(eap_id)

        if not eap:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Expanded access program not found",
            )

        return eap

    async def update(
        self,
        eap_id: UUID,
        data: ExpandedAccessProgramUpdate,
    ):
        eap = await self.get_by_id(eap_id)

        try:
            eap = await self.eap_repository.update(eap, data)
            await self.db.commit()
            return eap
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, eap_id: UUID) -> None:
        eap = await self.get_by_id(eap_id)

        try:
            await self.eap_repository.delete(eap)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise