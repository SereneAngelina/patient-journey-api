from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_db
from app.schemas.referral import ReferralCreate, ReferralRead, ReferralUpdate
from app.services.referral import ReferralService

router = APIRouter(prefix="/referrals", tags=["Referrals"])


@router.post("", response_model=ReferralRead, status_code=status.HTTP_201_CREATED)
async def create_referral(
    data: ReferralCreate,
    db: AsyncSession = Depends(get_db),
):
    return await ReferralService(db).create(data)


@router.get("", response_model=list[ReferralRead])
async def get_referrals(
    db: AsyncSession = Depends(get_db),
):
    return await ReferralService(db).get_all()


@router.get("/{referral_id}", response_model=ReferralRead)
async def get_referral(
    referral_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ReferralService(db).get_by_id(referral_id)


@router.patch("/{referral_id}", response_model=ReferralRead)
async def update_referral(
    referral_id: UUID,
    data: ReferralUpdate,
    db: AsyncSession = Depends(get_db),
):
    return await ReferralService(db).update(referral_id, data)


@router.delete("/{referral_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_referral(
    referral_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await ReferralService(db).delete(referral_id)