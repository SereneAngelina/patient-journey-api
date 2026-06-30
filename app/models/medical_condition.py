import uuid

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class MedicalCondition(Base):
    __tablename__ = "medical_conditions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    abbreviation: Mapped[str | None] = mapped_column(String(50), nullable=True)

    patients = relationship("Patient", back_populates="medical_condition")
    bookings = relationship("Booking", back_populates="medical_condition")
