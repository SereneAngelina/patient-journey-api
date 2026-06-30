from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.contact import ContactRepository
from app.repositories.hospital import HospitalRepository
from app.repositories.professional import ProfessionalRepository
from app.repositories.professional_role import ProfessionalRoleRepository
from app.schemas.professional import (
    ProfessionalCreate,
    ProfessionalUpdate,
)


class ProfessionalService:
    def __init__(self, db: AsyncSession):
        self.db = db

        self.professional_repository = ProfessionalRepository(db)
        self.professional_role_repository = ProfessionalRoleRepository(db)
        self.contact_repository = ContactRepository(db)
        self.hospital_repository = HospitalRepository(db)

    async def create(self, data: ProfessionalCreate):

        contact = await self.contact_repository.get_by_id(data.contact_id)

        if not contact:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contact not found",
            )

        existing = await self.professional_repository.get_by_contact_id(
            data.contact_id
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Professional already exists for this contact.",
            )

        hospital = await self.hospital_repository.get_by_id(data.hospital_id)

        if not hospital:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hospital not found",
            )

        role = await self.professional_role_repository.get_by_id(
            data.professional_role_id
        )

        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Professional role not found",
            )

        try:
            professional = await self.professional_repository.create(data)

            await self.db.commit()

            return professional

        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.professional_repository.get_all()

    async def get_by_id(self, professional_id: UUID):

        professional = await self.professional_repository.get_by_id(
            professional_id
        )

        if not professional:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Professional not found",
            )

        return professional

    async def update(
        self,
        professional_id: UUID,
        data: ProfessionalUpdate,
    ):

        professional = await self.get_by_id(professional_id)

        if data.hospital_id:

            hospital = await self.hospital_repository.get_by_id(
                data.hospital_id
            )

            if not hospital:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Hospital not found",
                )

        if data.professional_role_id:
            role = await self.professional_role_repository.get_by_id(
                data.professional_role_id
            )

            if not role:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Professional role not found",
                )

        try:
            professional = await self.professional_repository.update(
                professional,
                data,
            )

            await self.db.commit()

            return professional

        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, professional_id: UUID):

        professional = await self.get_by_id(professional_id)

        try:
            await self.professional_repository.delete(professional)

            await self.db.commit()

        except Exception:
            await self.db.rollback()
            raise