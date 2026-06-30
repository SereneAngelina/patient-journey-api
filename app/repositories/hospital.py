from uuid import UUID

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.hospital import Hospital
from app.schemas.hospital import HospitalCreate, HospitalUpdate


class HospitalRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: HospitalCreate) -> Hospital:
        hospital = Hospital(**data.model_dump())

        self.db.add(hospital)
        await self.db.flush()
        await self.db.refresh(hospital)

        return hospital

    async def get_by_id(self, hospital_id: UUID) -> Hospital | None:
        result = await self.db.execute(
            select(Hospital).where(Hospital.id == hospital_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Hospital]:
        result = await self.db.execute(select(Hospital))
        return list(result.scalars().all())

    async def get_by_name_and_city(
        self,
        name: str,
        city: str,
    ) -> Hospital | None:
        result = await self.db.execute(
            select(Hospital).where(
                and_(
                    Hospital.name == name,
                    Hospital.city == city,
                )
            )
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        hospital: Hospital,
        data: HospitalUpdate,
    ) -> Hospital:

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(hospital, field, value)

        await self.db.flush()
        await self.db.refresh(hospital)

        return hospital

    async def delete(self, hospital: Hospital):
        await self.db.delete(hospital)
        await self.db.flush()