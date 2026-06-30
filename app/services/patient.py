from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.contact import ContactRepository
from app.repositories.medical_condition import MedicalConditionRepository
from app.repositories.patient import PatientRepository
from app.repositories.professional import ProfessionalRepository
from app.schemas.patient import PatientCreate, PatientUpdate


class PatientService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.patient_repository = PatientRepository(db)
        self.contact_repository = ContactRepository(db)
        self.medical_condition_repository = MedicalConditionRepository(db)
        self.professional_repository = ProfessionalRepository(db)

    async def create(self, data: PatientCreate):
        await self._validate_create(data)

        try:
            patient = await self.patient_repository.create(data)
            await self.db.commit()
            return patient
        except Exception:
            await self.db.rollback()
            raise

    async def get_all(self):
        return await self.patient_repository.get_all()

    async def get_by_id(self, patient_id: UUID):
        patient = await self.patient_repository.get_by_id(patient_id)

        if not patient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Patient not found",
            )

        return patient

    async def update(self, patient_id: UUID, data: PatientUpdate):
        patient = await self.get_by_id(patient_id)

        if data.medical_condition_id:
            medical_condition = await self.medical_condition_repository.get_by_id(
                data.medical_condition_id
            )
            if not medical_condition:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Medical condition not found",
                )

        if data.physician_id:
            physician = await self.professional_repository.get_by_id(data.physician_id)
            if not physician:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Physician not found",
                )

        try:
            patient = await self.patient_repository.update(patient, data)
            await self.db.commit()
            return patient
        except Exception:
            await self.db.rollback()
            raise

    async def delete(self, patient_id: UUID) -> None:
        patient = await self.get_by_id(patient_id)

        try:
            await self.patient_repository.delete(patient)
            await self.db.commit()
        except Exception:
            await self.db.rollback()
            raise

    async def _validate_create(self, data: PatientCreate) -> None:
        contact = await self.contact_repository.get_by_id(data.contact_id)
        if not contact:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Contact not found",
            )

        existing_patient = await self.patient_repository.get_by_contact_id(data.contact_id)
        if existing_patient:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contact is already converted to a patient",
            )

        medical_condition = await self.medical_condition_repository.get_by_id(
            data.medical_condition_id
        )
        if not medical_condition:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Medical condition not found",
            )

        physician = await self.professional_repository.get_by_id(data.physician_id)
        if not physician:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Physician not found",
            )