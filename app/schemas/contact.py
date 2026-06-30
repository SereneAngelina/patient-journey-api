from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr


class ContactCreateRequest(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr


class ContactCreate(BaseModel):
    contact_profile_id: UUID


class ContactUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None


class ContactRead(BaseModel):
    id: UUID
    contact_profile_id: UUID
    first_name: str
    last_name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)