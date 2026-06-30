from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr


class ContactProfileBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr


class ContactProfileCreate(ContactProfileBase):
    pass


class ContactProfileUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None


class ContactProfileRead(ContactProfileBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)