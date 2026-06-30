import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class ExpandedAccessProgram(Base):
    __tablename__ = "expanded_access_programs"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    referral_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("referrals.id"),
        unique=True,
        nullable=False,
    )

    product: Mapped[str | None] = mapped_column(String(255), nullable=True)
    enrollment_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)


    referral = relationship("Referral", back_populates="expanded_access_program")
    eap_dossier = relationship(
        "EAPDossier", back_populates="expanded_access_program", uselist=False
    )