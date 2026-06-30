from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.contact_profile import (
    ContactProfileCreate,
    ContactProfileRead,
    ContactProfileUpdate,
)
from app.services.contact_profile import ContactProfileService

router = APIRouter(
    prefix="/contact-profiles",
    tags=["Contact Profiles"],
)


@router.post("", response_model=ContactProfileRead, status_code=status.HTTP_201_CREATED)
async def create_contact_profile(
    data: ContactProfileCreate,
    db: AsyncSession = Depends(get_db),
):
    return await ContactProfileService(db).create(data)


@router.get("", response_model=list[ContactProfileRead])
async def get_contact_profiles(
    db: AsyncSession = Depends(get_db),
):
    return await ContactProfileService(db).get_all()


@router.get("/{profile_id}", response_model=ContactProfileRead)
async def get_contact_profile(
    profile_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ContactProfileService(db).get_by_id(profile_id)


@router.patch("/{profile_id}", response_model=ContactProfileRead)
async def update_contact_profile(
    profile_id: UUID,
    data: ContactProfileUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ContactProfileService(db).update(profile_id, data)


@router.delete("/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contact_profile(
    profile_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ContactProfileService(db).delete(profile_id)