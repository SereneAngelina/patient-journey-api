from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.contact import ContactRepository
from app.repositories.contact_profile import ContactProfileRepository
from app.schemas.contact import ContactCreate, ContactUpdate
from app.schemas.contact_profile import ContactProfileCreate


class ContactService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.contact_repository = ContactRepository(db)
        self.contact_profile_repository = ContactProfileRepository(db)

    async def create(self, data: ContactCreate):
        existing_profile = await self.contact_profile_repository.get_by_email(
            data.email
        )

        if existing_profile:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contact profile with this email already exists.",
            )

        try:
            profile = await self.contact_profile_repository.create(
                ContactProfileCreate(
                    first_name=data.first_name,
                    last_name=data.last_name,
                    email=data.email,
                )
            )

            contact = await self.contact_repository.create(
                ContactCreate(contact_profile_id=profile.id)
            )

            await self.db.commit()

            return {
                "id": contact.id,
                "contact_profile_id": profile.id,
                "first_name": profile.first_name,
                "last_name": profile.last_name,
                "email": profile.email,
            }

        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.contact_repository.get_all()

    async def get_by_id(self, contact_id: UUID):
        contact = await self.contact_repository.get_by_id(contact_id)

        if not contact:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contact not found",
            )

        return contact

    async def update(self, contact_id: UUID, data: ContactUpdate):
        contact = await self.get_by_id(contact_id)

        if data.contact_profile_id:
            contact_profile = await self.contact_profile_repository.get_by_id(
                data.contact_profile_id
            )

            if not contact_profile:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Contact profile not found",
                )
        try:
            contact = await self.contact_repository.update(contact, data)
            await self.db.commit()
            return contact
        except Exception:
            await self.db.rollback()
            raise


    async def delete(self, contact_id: UUID) -> None:
        contact = await self.get_by_id(contact_id)
        try:
            await self.contact_repository.delete(contact)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise
