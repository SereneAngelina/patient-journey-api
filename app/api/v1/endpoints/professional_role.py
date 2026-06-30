# app/api/v1/endpoints/professional_role.py

from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.professional_role import ProfessionalRoleRead
from app.services.professional_role import ProfessionalRoleService

router = APIRouter(
    prefix="/professional-roles",
    tags=["Professional Roles"],
)


@router.get("", response_model=list[ProfessionalRoleRead])
async def get_professional_roles(
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalRoleService(db).get_all()


@router.get("/{role_id}", response_model=ProfessionalRoleRead)
async def get_professional_role(
    role_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalRoleService(db).get_by_id(role_id)