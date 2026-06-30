import uuid

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Referral(Base):
    __tablename__ = "referrals"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    patient_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("patients.id"),
        nullable=False,
    )

    patient = relationship("Patient", back_populates="referrals")

    clinical_trial = relationship(
        "ClinicalTrial",
        back_populates="referral",
        uselist=False,
    )

    expanded_access_program = relationship(
        "ExpandedAccessProgram",
        back_populates="referral",
        uselist=False,
    )