from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.hospital import HospitalRepository
from app.schemas.hospital import HospitalCreate, HospitalUpdate


class HospitalService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = HospitalRepository(db)

    async def create(self, data: HospitalCreate):
        existing = await self.repository.get_by_name_and_city(
            data.name,
            data.city,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Hospital already exists.",
            )
        try:
            hospital = await self.repository.create(data)
            await self.db.commit()
            return hospital

        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.repository.get_all()

    async def get_by_id(self, hospital_id: UUID):
        hospital = await self.repository.get_by_id(hospital_id)

        if not hospital:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Hospital not found",
            )

        return hospital

    async def update(
        self,
        hospital_id: UUID,
        data: HospitalUpdate,
    ):
        hospital = await self.get_by_id(hospital_id)

        try:
            hospital = await self.repository.update(hospital, data)

            await self.db.commit()

            return hospital

        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, hospital_id: UUID):
        hospital = await self.get_by_id(hospital_id)

        try:
            await self.repository.delete(hospital)
            await self.db.commit()

        except Exception:
            await self.db.rollback()
            raise