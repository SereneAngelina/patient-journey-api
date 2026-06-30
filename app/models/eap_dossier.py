import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class EAPDossier(Base):
    __tablename__ = "eap_dossiers"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    expanded_access_program_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("expanded_access_programs.id"),
        unique=True,
        nullable=False,
    )
    eap_number: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    expanded_access_program = relationship(
        "ExpandedAccessProgram", back_populates="eap_dossier"
    )