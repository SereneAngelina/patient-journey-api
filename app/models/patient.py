import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Patient(Base):
    __tablename__ = "patients"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    contact_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("contacts.id"),
        unique=True,
        nullable=False,
    )

    medical_condition_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("medical_conditions.id"),
        nullable=True,
    )

    physician_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("professionals.id"),
        nullable=True,
    )

    first_contact_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    initial_consult_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )

    contact = relationship("Contact", back_populates="patient")
    medical_condition = relationship("MedicalCondition", back_populates="patients")
    physician = relationship("Professional", back_populates="patients")
    referrals = relationship("Referral", back_populates="patient")