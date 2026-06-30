from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.professional_role import ProfessionalRoleRepository


class ProfessionalRoleService:
    def __init__(self, db: AsyncSession):
        self.repository = ProfessionalRoleRepository(db)

    async def get_all(self):
        return await self.repository.get_all()

    async def get_by_id(self, role_id: UUID):
        role = await self.repository.get_by_id(role_id)

        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Professional role not found",
            )

        return role