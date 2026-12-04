
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.employees.models import Employee
from app.onboarding.models import Onboarding as OnboardingModel  # noqa: F401
from app.skills.models import ProficiencyLevel
from app.skills.schemas import EmployeeSkillAssign
from app.skills.service import assign_or_update_skill


def seed_proficiency_levels(db: Session):
    proficiency_ranks = db.scalars(
        select(ProficiencyLevel.rank)
    ).all()

    proficiency_levels = {
        1: "beginner",
        2: "intermediate",
        3: "advanced",
        4: "expert",
    }

    for rank, slug in proficiency_levels.items():
        if rank not in proficiency_ranks:
            db.add(
                ProficiencyLevel(
                    slug=slug,
                    rank=rank,
                )
            )
            print(f"Proficiency level '{slug}' seeded successfully.")
        else:
            print(f"Proficiency level '{slug}' already exists.")

    db.commit()


def seed_demo_data(db: Session):
    employees = [
        {
            "first_name": "Mohamad",
            "last_name": "Katramez",
            "email": "mohamad@example.com",
            "hire_date": date(2025, 1, 15),
            "job_level": "Senior",
            "department": "IT",
            "skills": [
                ("Python", "advanced"),
                ("SQLAlchemy", "intermediate"),
            ],
        },
        {
            "first_name": "Anna",
            "last_name": "Becker",
            "email": "anna.becker@example.com",
            "hire_date": date(2024, 3, 10),
            "job_level": "Senior",
            "department": "Backend Development",
            "skills": [
                ("Python", "advanced"),
                ("SQLAlchemy", "expert"),
                ("Docker", "intermediate"),
            ],
        },
        {
            "first_name": "Cara",
            "last_name": "Schmidt",
            "email": "cara.schmidt@example.com",
            "hire_date": date(2025, 6, 1),
            "job_level": "Mid",
            "department": "Backend Development",
            "skills": [
                ("Python", "beginner"),
                ("FastAPI", "intermediate"),
                ("SQLAlchemy", "beginner"),
            ],
        },
        {
            "first_name": "Ben",
            "last_name": "Weber",
            "email": "ben.weber@example.com",
            "hire_date": date(2023, 8, 15),
            "job_level": "Senior",
            "department": "DevOps",
            "skills": [
                ("Docker", "expert"),
                ("Kubernetes", "advanced"),
                ("Python", "intermediate"),
            ],
        },
        {
            "first_name": "Lena",
            "last_name": "Fischer",
            "email": "lena.fischer@example.com",
            "hire_date": date(2026, 1, 12),
            "job_level": "Junior",
            "department": "Frontend Development",
            "skills": [
                ("React", "intermediate"),
                ("TypeScript", "beginner"),
            ],
        },
    ]

    for employee_data in employees:
        employee_email = employee_data["email"]

        employee = db.scalar(
            select(Employee).where(Employee.email == employee_email)
        )

        if employee is None:
            employee = Employee(
                first_name=employee_data["first_name"],
                last_name=employee_data["last_name"],
                email=employee_email,
                hire_date=employee_data["hire_date"],
                job_level=employee_data["job_level"],
                department=employee_data["department"],
            )

            db.add(employee)
            db.flush()

            print(f"Employee '{employee_email}' created successfully.")
        else:
            print(f"Employee '{employee_email}' already exists.")

        for skill_name, proficiency_level_name in employee_data["skills"]:
            skill = EmployeeSkillAssign(
                employee_email=employee_email,
                skill_name=skill_name,
                proficiency_level_name=proficiency_level_name,
            )

            assign_or_update_skill(db, skill)

    db.commit()
    print("Demo data seeded successfully.")


if __name__ == "__main__":
    db = SessionLocal()

    try:
        seed_proficiency_levels(db)
        seed_demo_data(db)
    finally:
        db.close()
