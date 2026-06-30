from fastapi import APIRouter

from app.api.v1.endpoints.booking import router as booking_router
from app.api.v1.endpoints.clinical_trial import router as clinical_trial_router
from app.api.v1.endpoints.contact import router as contact_router
from app.api.v1.endpoints.contact_profile import router as contact_profile_router
from app.api.v1.endpoints.eap_dossier import router as eap_dossier_router
from app.api.v1.endpoints.expanded_access_program import (
    router as expanded_access_program_router,
)
from app.api.v1.endpoints.hospital import router as hospital_router
from app.api.v1.endpoints.medical_condition import router as medical_condition_router
from app.api.v1.endpoints.patient import router as patient_router
from app.api.v1.endpoints.professional import (
    router as professional_router,
)
from app.api.v1.endpoints.professional_role import router as professional_role_router
from app.api.v1.endpoints.referral import router as referral_router

api_router = APIRouter()
api_router.include_router(medical_condition_router)
api_router.include_router(patient_router)
api_router.include_router(professional_role_router)
api_router.include_router(professional_router)
api_router.include_router(referral_router)
api_router.include_router(clinical_trial_router)
api_router.include_router(contact_profile_router)
api_router.include_router(expanded_access_program_router)
api_router.include_router(hospital_router)
api_router.include_router(eap_dossier_router)
api_router.include_router(contact_router)
api_router.include_router(booking_router)

