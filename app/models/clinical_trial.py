import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class ClinicalTrial(Base):
    __tablename__ = "clinical_trials"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    referral_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("referrals.id"),
        unique=True,
        nullable=False,
    )

    trial_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    eligible: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    ineligible_reason: Mapped[str | None] = mapped_column(String(500), nullable=True)
    ct_referral_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    ct_outcome: Mapped[str | None] = mapped_column(String(255), nullable=True)

    referral = relationship("Referral", back_populates="clinical_trial")