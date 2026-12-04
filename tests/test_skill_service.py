from datetime import date

from app.employees.models import Employee
from app.skills.models import ProficiencyLevel
from app.skills.schemas import EmployeeSkillAssign
from app.skills.service import assign_or_update_skill, search_employees_by_skill


def test_assign_or_update_skill_creates_new_assignment(db_session):
    employee = Employee(
        first_name="Mo",
        last_name="Katramez",
        email="mo@siemens.de",
        department="IT",
        hire_date=date(2027, 1, 1),
        job_level="Senior",
    )
    proficiency_level = ProficiencyLevel(
        slug="expert",
        rank=4,
    )

    db_session.add(employee)
    db_session.add(proficiency_level)

    db_session.flush()

    employee_skill = EmployeeSkillAssign(
        employee_email=employee.email,
        skill_name="Backend",
        proficiency_level_name=proficiency_level.slug,
    )

    assign_data = assign_or_update_skill(db_session, employee_skill)

    assert assign_data.skill.name == "Backend"
    assert assign_data.proficiency_level.slug == "expert"


def test_search_employees_by_skill_and_minimum_proficiency(db_session):
    beginner = ProficiencyLevel(slug="beginner", rank=1)
    intermediate = ProficiencyLevel(slug="intermediate", rank=2)
    advanced = ProficiencyLevel(slug="advanced", rank=3)

    employee_beginner = Employee(
        first_name="Ali",
        last_name="Beginner",
        email="ali@example.com",
        department="IT",
        hire_date=date(2027, 1, 1),
        job_level="Junior",
    )

    employee_advanced = Employee(
        first_name="Omar",
        last_name="Advanced",
        email="omar@example.com",
        department="IT",
        hire_date=date(2027, 1, 1),
        job_level="Senior",
    )

    db_session.add_all([
        beginner,
        intermediate,
        advanced,
        employee_beginner,
        employee_advanced,
    ])
    db_session.flush()

    assign_or_update_skill(
        db_session,
        EmployeeSkillAssign(
            employee_email=employee_beginner.email,
            skill_name="Python",
            proficiency_level_name="beginner",
        ),
    )

    assign_or_update_skill(
        db_session,
        EmployeeSkillAssign(
            employee_email=employee_advanced.email,
            skill_name="Python",
            proficiency_level_name="advanced",
        ),
    )

    results = search_employees_by_skill(
        db_session,
        skill_name="Python",
        proficiency_level_name="intermediate",
    )

    assert len(results) == 1
    assert results[0].email == employee_advanced.email