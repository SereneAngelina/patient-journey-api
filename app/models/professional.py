import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Professional(Base):
    __tablename__ = "professionals"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    contact_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("contacts.id"),
        unique=True,
        nullable=False,
    )

    hospital_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("hospitals.id"),
        nullable=True,
    )

    professional_role_id: Mapped[UUID] = mapped_column(
        ForeignKey("professional_roles.id"),
        nullable=False,
    )

    job_title: Mapped[str | None] = mapped_column(String(100), nullable=True)
    specialization: Mapped[str | None] = mapped_column(String(100), nullable=True)
    medical_license_number: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    contact = relationship("Contact", back_populates="professional")
    hospital = relationship("Hospital", back_populates="professionals")
    professional_role = relationship(
        "ProfessionalRole", back_populates="professionals")
    patients = relationship("Patient", back_populates="physician")