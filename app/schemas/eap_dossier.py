from uuid import UUID

from pydantic import BaseModel, ConfigDict


class EAPDossierBase(BaseModel):
    expanded_access_program_id: UUID
    eap_number: str


class EAPDossierCreate(EAPDossierBase):
    pass


class EAPDossierUpdate(BaseModel):
    eap_number: str | None = None


class EAPDossierRead(EAPDossierBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)