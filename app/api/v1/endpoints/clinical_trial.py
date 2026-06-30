from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.clinical_trial import (
    ClinicalTrialCreate,
    ClinicalTrialRead,
    ClinicalTrialUpdate,
)
from app.services.clinical_trial import ClinicalTrialService

router = APIRouter(prefix="/clinical-trials", tags=["Clinical Trials"])


@router.post("", response_model=ClinicalTrialRead, status_code=status.HTTP_201_CREATED)
async def create_clinical_trial(
    data: ClinicalTrialCreate,
    db: AsyncSession = Depends(get_db),
):
    return await ClinicalTrialService(db).create(data)


@router.get("", response_model=list[ClinicalTrialRead])
async def get_clinical_trials(
    db: AsyncSession = Depends(get_db),
):
    return await ClinicalTrialService(db).get_all()


@router.get("/{clinical_trial_id}", response_model=ClinicalTrialRead)
async def get_clinical_trial(
    clinical_trial_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ClinicalTrialService(db).get_by_id(clinical_trial_id)


@router.patch("/{clinical_trial_id}", response_model=ClinicalTrialRead)
async def update_clinical_trial(
    clinical_trial_id: UUID,
    data: ClinicalTrialUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ClinicalTrialService(db).update(clinical_trial_id, data)


@router.delete("/{clinical_trial_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_clinical_trial(
    clinical_trial_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ClinicalTrialService(db).delete(clinical_trial_id)