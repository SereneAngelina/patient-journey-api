from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingUpdate


class BookingRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: BookingCreate) -> Booking:
        booking = Booking(**data.model_dump())
        self.db.add(booking)
        await self.db.flush()
        await self.db.refresh(booking)
        return booking

    async def get_by_id(self, booking_id: UUID) -> Booking | None:
        result = await self.db.execute(select(Booking).where(Booking.id == booking_id))
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Booking]:
        result = await self.db.execute(select(Booking))
        return list(result.scalars().all())

    async def update(self, booking: Booking, data: BookingUpdate) -> Booking:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(booking, field, value)

        await self.db.flush()
        await self.db.refresh(booking)
        return booking

    async def delete(self, booking: Booking) -> None:
        await self.db.delete(booking)
        await self.db.flush()