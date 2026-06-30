from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.professional import (
    ProfessionalCreate,
    ProfessionalRead,
    ProfessionalUpdate,
)
from app.services.professional import ProfessionalService

router = APIRouter(
    prefix="/professionals",
    tags=["Professionals"],
)


@router.post(
    "",
    response_model=ProfessionalRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_professional(
    data: ProfessionalCreate,
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalService(db).create(data)


@router.get("", response_model=list[ProfessionalRead])
async def get_professionals(
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalService(db).get_all()


@router.get("/{professional_id}", response_model=ProfessionalRead)
async def get_professional(
    professional_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalService(db).get_by_id(professional_id)


@router.patch("/{professional_id}", response_model=ProfessionalRead)
async def update_professional(
    professional_id: UUID,
    data: ProfessionalUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ProfessionalService(db).update(
        professional_id,
        data,
    )


@router.delete(
    "/{professional_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_professional(
    professional_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ProfessionalService(db).delete(professional_id)