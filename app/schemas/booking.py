from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class BookingBase(BaseModel):
    contact_id: UUID
    medical_condition_id: UUID
    booking_date: datetime
    reminder_date: datetime | None = None
    no_show: bool = False


class BookingCreate(BookingBase):
    pass


class BookingUpdate(BaseModel):
    booking_date: datetime | None = None
    reminder_date: datetime | None = None
    no_show: bool | None = None
    medical_condition_id: UUID | None = None


class BookingRead(BookingBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)