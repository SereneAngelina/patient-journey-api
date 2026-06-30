# app/services/medical_condition.py
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.medical_condition import MedicalConditionRepository
from app.schemas.medical_condition import MedicalConditionCreate, MedicalConditionUpdate


class MedicalConditionService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = MedicalConditionRepository(db)

    async def create(self, data: MedicalConditionCreate):
        existing = await self.repository.get_by_name(data.name)

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Medical condition already exists.",
            )

        try:
            medical_condition = await self.repository.create(data)
            await self.db.commit()
            return medical_condition
        except Exception:
            await self.db.rollback()
            raise

    async def get_by_id(self, medical_condition_id: UUID):
        medical_condition = await self.repository.get_by_id(medical_condition_id)

        if not medical_condition:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medical condition not found",
            )

        return medical_condition

    async def get_all(self):
        return await self.repository.get_all()

    async def update(
        self,
        medical_condition_id: UUID,
        data: MedicalConditionUpdate,
    ):
        medical_condition = await self.get_by_id(medical_condition_id)

        if data.name:
            existing = await self.repository.get_by_name(data.name)

            if existing and existing.id != medical_condition_id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Medical condition already exists.",
                )

        try:
            medical_condition = await self.repository.update(medical_condition, data)
            await self.db.commit()
            return medical_condition
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, medical_condition_id: UUID) -> None:
        medical_condition = await self.get_by_id(medical_condition_id)

        try:
            await self.repository.delete(medical_condition)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise