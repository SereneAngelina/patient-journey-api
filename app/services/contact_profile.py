from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.contact_profile import ContactProfileRepository
from app.schemas.contact_profile import ContactProfileCreate, ContactProfileUpdate


class ContactProfileService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = ContactProfileRepository(db)

    async def create(self, data: ContactProfileCreate):
        existing = await self.repository.get_by_email(data.email)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contact profile with this email already exists.",
            )
        
        try:
            profile = await self.repository.create(data)
            await self.db.commit()
            return profile
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.repository.get_all()

    async def get_by_id(self, profile_id: UUID):
        profile = await self.repository.get_by_id(profile_id)

        if not profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contact profile not found",
            )

        return profile

    async def update(self, profile_id: UUID, data: ContactProfileUpdate):
        if data.email:
            existing = await self.repository.get_by_email(data.email)

            if existing and existing.id != profile_id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Contact profile with this email already exists.",
                )
        profile = await self.get_by_id(profile_id)
        try:
            profile = await self.repository.update(profile, data)
            await self.db.commit()
            return profile
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, profile_id: UUID) -> None:
        profile = await self.get_by_id(profile_id)
        try:
            await self.repository.delete(profile)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise