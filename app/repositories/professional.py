from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.professional import Professional
from app.schemas.professional import (
    ProfessionalCreate,
    ProfessionalUpdate,
)


class ProfessionalRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: ProfessionalCreate) -> Professional:
        professional = Professional(**data.model_dump())

        self.db.add(professional)
        await self.db.flush()
        await self.db.refresh(professional)

        return professional

    async def get_by_id(self, professional_id: UUID) -> Professional | None:
        result = await self.db.execute(
            select(Professional).where(Professional.id == professional_id)
        )

        return result.scalar_one_or_none()

    async def get_by_contact_id(self, contact_id: UUID) -> Professional | None:
        result = await self.db.execute(
            select(Professional).where(Professional.contact_id == contact_id)
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Professional]:
        result = await self.db.execute(select(Professional))

        return list(result.scalars().all())
    

    async def update(
        self,
        professional: Professional,
        data: ProfessionalUpdate,
    ) -> Professional:

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(professional, field, value)

        await self.db.flush()
        await self.db.refresh(professional)

        return professional

    async def delete(self, professional: Professional):
        await self.db.delete(professional)
        await self.db.flush()