from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.contact_profile import ContactProfile
from app.schemas.contact_profile import ContactProfileCreate, ContactProfileUpdate


class ContactProfileRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: ContactProfileCreate) -> ContactProfile:
        profile = ContactProfile(**data.model_dump())
        self.db.add(profile)
        await self.db.flush()
        await self.db.refresh(profile)
        return profile

    async def get_by_id(self, profile_id: UUID) -> ContactProfile | None:
        result = await self.db.execute(
            select(ContactProfile).where(ContactProfile.id == profile_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[ContactProfile]:
        result = await self.db.execute(select(ContactProfile))
        return list(result.scalars().all())

    async def get_by_email(self, email: str) -> ContactProfile | None:
        result = await self.db.execute(
            select(ContactProfile).where(ContactProfile.email == email)
        )
        return result.scalar_one_or_none()

    async def update(
        self,
        profile: ContactProfile,
        data: ContactProfileUpdate,
    ) -> ContactProfile:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(profile, field, value)

        await self.db.flush()
        await self.db.refresh(profile)
        return profile

    async def delete(self, profile: ContactProfile) -> None:
        await self.db.delete(profile)
        await self.db.flush()