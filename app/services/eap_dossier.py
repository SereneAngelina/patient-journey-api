from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.eap_dossier import EAPDossierRepository
from app.repositories.expanded_access_program import ExpandedAccessProgramRepository
from app.schemas.eap_dossier import EAPDossierCreate, EAPDossierUpdate


class EAPDossierService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.eap_dossier_repository = EAPDossierRepository(db)
        self.eap_repository = ExpandedAccessProgramRepository(db)

    async def create(self, data: EAPDossierCreate):
        eap = await self.eap_repository.get_by_id(data.expanded_access_program_id)

        if not eap:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Expanded access program not found",
            )

        existing = await self.eap_dossier_repository.get_by_expanded_access_program_id(
            data.expanded_access_program_id
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="EAP dossier already exists for this expanded access program",
            )

        try:
            eap_dossier = await self.eap_dossier_repository.create(data)
            await self.db.commit()
            return eap_dossier
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.eap_dossier_repository.get_all()

    async def get_by_id(self, eap_dossier_id: UUID):
        eap_dossier = await self.eap_dossier_repository.get_by_id(eap_dossier_id)

        if not eap_dossier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="EAP dossier not found",
            )

        return eap_dossier

    async def update(self, eap_dossier_id: UUID, data: EAPDossierUpdate):
        eap_dossier = await self.get_by_id(eap_dossier_id)

        try:
            eap_dossier = await self.eap_dossier_repository.update(eap_dossier, data)
            await self.db.commit()
            return eap_dossier
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, eap_dossier_id: UUID) -> None:
        eap_dossier = await self.get_by_id(eap_dossier_id)

        try:
            await self.eap_dossier_repository.delete(eap_dossier)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise