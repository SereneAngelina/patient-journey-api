import asyncio

from sqlalchemy import select

from app.db.session import async_session_factory
from app.models.medical_condition import MedicalCondition
from app.models.professional_role import ProfessionalRole


async def seed_data() -> None:
    async with async_session_factory() as session:
        for role in ["Physician", "Pharmacist"]:
            result = await session.execute(
                select(ProfessionalRole).where(ProfessionalRole.name == role)
            )
            if result.scalar_one_or_none() is None:
                session.add(ProfessionalRole(name=role))

        conditions = [
            ("Glioblastoma", "GBM"),
            ("Duchenne Muscular Dystrophy", "DMD"),
            ("Amyotrophic Lateral Sclerosis", "ALS"),
        ]

        for name, abbreviation in conditions:
            result = await session.execute(
                select(MedicalCondition).where(MedicalCondition.name == name)
            )
            if result.scalar_one_or_none() is None:
                session.add(
                    MedicalCondition(name=name, abbreviation=abbreviation)
                )

        await session.commit()


if __name__ == "__main__":
    asyncio.run(seed_data())