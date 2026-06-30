from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.hospital import (
    HospitalCreate,
    HospitalRead,
    HospitalUpdate,
)
from app.services.hospital import HospitalService

router = APIRouter(
    prefix="/hospitals",
    tags=["Hospitals"],
)


@router.post(
    "",
    response_model=HospitalRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_hospital(
    data: HospitalCreate,
    db: AsyncSession = Depends(get_db),
):
    return await HospitalService(db).create(data)


@router.get("", response_model=list[HospitalRead])
async def get_hospitals(
    db: AsyncSession = Depends(get_db),
):
    return await HospitalService(db).get_all()


@router.get("/{hospital_id}", response_model=HospitalRead)
async def get_hospital(
    hospital_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await HospitalService(db).get_by_id(hospital_id)


@router.patch("/{hospital_id}", response_model=HospitalRead)
async def update_hospital(
    hospital_id: UUID,
    data: HospitalUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await HospitalService(db).update(
        hospital_id,
        data,
    )


@router.delete(
    "/{hospital_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_hospital(
    hospital_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await HospitalService(db).delete(hospital_id)