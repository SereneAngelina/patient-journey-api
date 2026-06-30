from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.professional_role import ProfessionalRole


class ProfessionalRoleRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[ProfessionalRole]:
        result = await self.db.execute(select(ProfessionalRole))
        return list(result.scalars().all())

    async def get_by_id(self, role_id: UUID) -> ProfessionalRole | None:
        result = await self.db.execute(
            select(ProfessionalRole).where(ProfessionalRole.id == role_id)
        )
        return result.scalar_one_or_none()