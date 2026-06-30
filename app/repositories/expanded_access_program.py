from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.expanded_access_program import ExpandedAccessProgram
from app.schemas.expanded_access_program import (
    ExpandedAccessProgramCreate,
    ExpandedAccessProgramUpdate,
)


class ExpandedAccessProgramRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(
        self,
        data: ExpandedAccessProgramCreate,
    ) -> ExpandedAccessProgram:
        eap = ExpandedAccessProgram(**data.model_dump())
        self.db.add(eap)
        await self.db.flush()
        await self.db.refresh(eap)
        return eap

    async def get_by_id(self, eap_id: UUID) -> ExpandedAccessProgram | None:
        result = await self.db.execute(
            select(ExpandedAccessProgram).where(ExpandedAccessProgram.id == eap_id)
        )
        return result.scalar_one_or_none()

    async def get_by_referral_id(
        self,
        referral_id: UUID,
    ) -> ExpandedAccessProgram | None:
        result = await self.db.execute(
            select(ExpandedAccessProgram).where(
                ExpandedAccessProgram.referral_id == referral_id
            )
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[ExpandedAccessProgram]:
        result = await self.db.execute(select(ExpandedAccessProgram))
        return list(result.scalars().all())

    async def update(
        self,
        eap: ExpandedAccessProgram,
        data: ExpandedAccessProgramUpdate,
    ) -> ExpandedAccessProgram:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(eap, field, value)

        await self.db.flush()
        await self.db.refresh(eap)
        return eap

    async def delete(self, eap: ExpandedAccessProgram) -> None:
        await self.db.delete(eap)
        await self.db.flush()