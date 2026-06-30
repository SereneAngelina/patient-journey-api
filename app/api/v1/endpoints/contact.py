from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.contact import ContactCreateRequest, ContactRead, ContactUpdate
from app.services.contact import ContactService

router = APIRouter(prefix="/contacts", tags=["Contacts"])


@router.post("", response_model=ContactRead, status_code=status.HTTP_201_CREATED)
async def create_contact(
    data: ContactCreateRequest,
    db: AsyncSession = Depends(get_db),
):
    return await ContactService(db).create(data)


@router.get("", response_model=list[ContactRead])
async def get_contacts(
    db: AsyncSession = Depends(get_db),
):
    return await ContactService(db).get_all()


@router.get("/{contact_id}", response_model=ContactRead)
async def get_contact(
    contact_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ContactService(db).get_by_id(contact_id)


@router.patch("/{contact_id}", response_model=ContactRead)
async def update_contact(
    contact_id: UUID,
    data: ContactUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ContactService(db).update(contact_id, data)


@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contact(
    contact_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ContactService(db).delete(contact_id)
