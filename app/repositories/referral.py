from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.referral import Referral
from app.schemas.referral import ReferralCreate, ReferralUpdate


class ReferralRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: ReferralCreate) -> Referral:
        referral = Referral(**data.model_dump())
        self.db.add(referral)
        await self.db.flush()
        await self.db.refresh(referral)
        return referral

    async def get_by_id(self, referral_id: UUID) -> Referral | None:
        result = await self.db.execute(
            select(Referral).where(Referral.id == referral_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Referral]:
        result = await self.db.execute(select(Referral))
        return list(result.scalars().all())

    async def update(self, referral: Referral, data: ReferralUpdate) -> Referral:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(referral, field, value)

        await self.db.flush()
        await self.db.refresh(referral)
        return referral

    async def delete(self, referral: Referral) -> None:
        await self.db.delete(referral)
        await self.db.flush()