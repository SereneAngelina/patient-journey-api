import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    contact_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("contacts.id"),
        nullable=False,
    )

    medical_condition_id: Mapped[int] = mapped_column(
        ForeignKey("medical_conditions.id"),
        nullable=False,
    )

    booking_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    reminder_date: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    no_show: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    contact = relationship("Contact", back_populates="bookings")
    medical_condition = relationship(
        "MedicalCondition",back_populates="bookings"
    )
