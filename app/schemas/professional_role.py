from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProfessionalRoleRead(BaseModel):
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)