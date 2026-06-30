from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.eap_dossier import (
    EAPDossierCreate,
    EAPDossierRead,
    EAPDossierUpdate,
)
from app.services.eap_dossier import EAPDossierService

router = APIRouter(
    prefix="/eap-dossiers",
    tags=["EAP Dossiers"],
)


@router.post("", response_model=EAPDossierRead, status_code=status.HTTP_201_CREATED)
async def create_eap_dossier(
    data: EAPDossierCreate,
    db: AsyncSession = Depends(get_db),
):
    return await EAPDossierService(db).create(data)


@router.get("", response_model=list[EAPDossierRead])
async def get_eap_dossiers(
    db: AsyncSession = Depends(get_db),
):
    return await EAPDossierService(db).get_all()


@router.get("/{eap_dossier_id}", response_model=EAPDossierRead)
async def get_eap_dossier(
    eap_dossier_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await EAPDossierService(db).get_by_id(eap_dossier_id)


@router.patch("/{eap_dossier_id}", response_model=EAPDossierRead)
async def update_eap_dossier(
    eap_dossier_id: UUID,
    data: EAPDossierUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await EAPDossierService(db).update(eap_dossier_id, data)


@router.delete("/{eap_dossier_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_eap_dossier(
    eap_dossier_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await EAPDossierService(db).delete(eap_dossier_id)