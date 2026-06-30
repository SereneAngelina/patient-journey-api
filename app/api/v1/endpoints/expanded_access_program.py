from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.expanded_access_program import (
    ExpandedAccessProgramCreate,
    ExpandedAccessProgramRead,
    ExpandedAccessProgramUpdate,
)
from app.services.expanded_access_program import ExpandedAccessProgramService

router = APIRouter(
    prefix="/expanded-access-programs",
    tags=["Expanded Access Programs"],
)


@router.post(
    "",
    response_model=ExpandedAccessProgramRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_expanded_access_program(
    data: ExpandedAccessProgramCreate,
    db: AsyncSession = Depends(get_db),
):
    return await ExpandedAccessProgramService(db).create(data)


@router.get("", response_model=list[ExpandedAccessProgramRead])
async def get_expanded_access_programs(
    db: AsyncSession = Depends(get_db),
):
    return await ExpandedAccessProgramService(db).get_all()


@router.get("/{eap_id}", response_model=ExpandedAccessProgramRead)
async def get_expanded_access_program(
    eap_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ExpandedAccessProgramService(db).get_by_id(eap_id)


@router.patch("/{eap_id}", response_model=ExpandedAccessProgramRead)
async def update_expanded_access_program(
    eap_id: UUID,
    data: ExpandedAccessProgramUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ExpandedAccessProgramService(db).update(eap_id, data)


@router.delete("/{eap_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expanded_access_program(
    eap_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ExpandedAccessProgramService(db).delete(eap_id)