from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.eap_dossier import EAPDossier
from app.schemas.eap_dossier import EAPDossierCreate, EAPDossierUpdate


class EAPDossierRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: EAPDossierCreate) -> EAPDossier:
        eap_dossier = EAPDossier(**data.model_dump())
        self.db.add(eap_dossier)
        await self.db.flush()
        await self.db.refresh(eap_dossier)
        return eap_dossier

    async def get_by_id(self, eap_dossier_id: UUID) -> EAPDossier | None:
        result = await self.db.execute(
            select(EAPDossier).where(EAPDossier.id == eap_dossier_id)
        )
        return result.scalar_one_or_none()

    async def get_by_expanded_access_program_id(
        self,
        expanded_access_program_id: UUID,
    ) -> EAPDossier | None:
        result = await self.db.execute(
            select(EAPDossier).where(
                EAPDossier.expanded_access_program_id == expanded_access_program_id
            )
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[EAPDossier]:
        result = await self.db.execute(select(EAPDossier))
        return list(result.scalars().all())

    async def update(
        self,
        eap_dossier: EAPDossier,
        data: EAPDossierUpdate,
    ) -> EAPDossier:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(eap_dossier, field, value)

        await self.db.flush()
        await self.db.refresh(eap_dossier)
        return eap_dossier

    async def delete(self, eap_dossier: EAPDossier) -> None:
        await self.db.delete(eap_dossier)
        await self.db.flush()