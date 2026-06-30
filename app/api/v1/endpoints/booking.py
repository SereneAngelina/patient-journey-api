from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.booking import BookingCreate, BookingRead, BookingUpdate
from app.services.booking import BookingService

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("", response_model=BookingRead, status_code=status.HTTP_201_CREATED)
async def create_booking(
    data: BookingCreate,
    db: AsyncSession = Depends(get_db),
):
    return await BookingService(db).create(data)


@router.get("", response_model=list[BookingRead])
async def get_bookings(
    db: AsyncSession = Depends(get_db),
):
    return await BookingService(db).get_all()


@router.get("/{booking_id}", response_model=BookingRead)
async def get_booking(
    booking_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await BookingService(db).get_by_id(booking_id)


@router.patch("/{booking_id}", response_model=BookingRead)
async def update_booking(
    booking_id: UUID,
    data: BookingUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await BookingService(db).update(booking_id, data)


@router.delete("/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_booking(
    booking_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await BookingService(db).delete(booking_id)