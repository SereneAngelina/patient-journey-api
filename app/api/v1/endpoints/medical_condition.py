from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.medical_condition import (
    MedicalConditionCreate,
    MedicalConditionRead,
    MedicalConditionUpdate,
)
from app.services.medical_condition import MedicalConditionService

router = APIRouter(prefix="/medical-conditions", tags=["Medical Conditions"])


@router.post("", response_model=MedicalConditionRead, status_code=status.HTTP_201_CREATED)
async def create_medical_condition(
    data: MedicalConditionCreate,
    db: AsyncSession = Depends(get_db),
):
    return await MedicalConditionService(db).create(data)


@router.get("", response_model=list[MedicalConditionRead])
async def get_medical_conditions(db: AsyncSession = Depends(get_db)):
    return await MedicalConditionService(db).get_all()


@router.get("/{medical_condition_id}", response_model=MedicalConditionRead)
async def get_medical_condition(
    medical_condition_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await MedicalConditionService(db).get_by_id(medical_condition_id)


@router.patch("/{medical_condition_id}", response_model=MedicalConditionRead)
async def update_medical_condition(
    medical_condition_id: UUID,
    data: MedicalConditionUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await MedicalConditionService(db).update(medical_condition_id, data)


@router.delete("/{medical_condition_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_medical_condition(
    medical_condition_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await MedicalConditionService(db).delete(medical_condition_id)