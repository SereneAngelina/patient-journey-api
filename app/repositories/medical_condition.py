# app/repositories/medical_condition.py
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.medical_condition import MedicalCondition
from app.schemas.medical_condition import MedicalConditionCreate, MedicalConditionUpdate


class MedicalConditionRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: MedicalConditionCreate) -> MedicalCondition:
        medical_condition = MedicalCondition(**data.model_dump())
        self.db.add(medical_condition)
        await self.db.flush()
        await self.db.refresh(medical_condition)
        return medical_condition

    async def get_by_id(self, medical_condition_id: UUID) -> MedicalCondition | None:
        result = await self.db.execute(
            select(MedicalCondition).where(MedicalCondition.id == medical_condition_id)
        )
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> MedicalCondition | None:
        result = await self.db.execute(
            select(MedicalCondition).where(MedicalCondition.name == name)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[MedicalCondition]:
        result = await self.db.execute(select(MedicalCondition))
        return list(result.scalars().all())

    async def update(
        self,
        medical_condition: MedicalCondition,
        data: MedicalConditionUpdate,
    ) -> MedicalCondition:
        update_data = data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(medical_condition, field, value)

        await self.db.flush()
        await self.db.refresh(medical_condition)
        return medical_condition

    async def delete(self, medical_condition: MedicalCondition) -> None:
        await self.db.delete(medical_condition)
        await self.db.flush()