from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.booking import BookingRepository
from app.repositories.contact import ContactRepository
from app.repositories.medical_condition import MedicalConditionRepository
from app.schemas.booking import BookingCreate, BookingUpdate


class BookingService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.booking_repository = BookingRepository(db)
        self.contact_repository = ContactRepository(db)
        self.medical_condition_repository = MedicalConditionRepository(db)

    async def create(self, data: BookingCreate):
        contact = await self.contact_repository.get_by_id(data.contact_id)
        if not contact:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contact not found",
            )

        medical_condition = await self.medical_condition_repository.get_by_id(
            data.medical_condition_id
        )
        if not medical_condition:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medical condition not found",
            )

        try:
            booking = await self.booking_repository.create(data)
            await self.db.commit()
            return booking
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.booking_repository.get_all()

    async def get_by_id(self, booking_id: UUID):
        booking = await self.booking_repository.get_by_id(booking_id)

        if not booking:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Booking not found",
            )

        return booking

    async def update(self, booking_id: UUID, data: BookingUpdate):
        booking = await self.get_by_id(booking_id)

        if data.medical_condition_id:
            medical_condition = await self.medical_condition_repository.get_by_id(
                data.medical_condition_id
            )
            if not medical_condition:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Medical condition not found",
                )
        try:
            booking = await self.booking_repository.update(booking, data)
            await self.db.commit()
            return booking
        except Exception:
            await self.db.rollback()
            raise


    async def delete(self, booking_id: UUID) -> None:
        booking = await self.get_by_id(booking_id)
        try:
            await self.booking_repository.delete(booking)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise
