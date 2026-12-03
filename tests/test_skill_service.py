from app.skills.schemas import EmployeeSkillAssign
from app.skills.service import assign_or_update_skill
from app.employees.models import Employee
from app.skills.models import ProficiencyLevel
from datetime import date

def test_assign_or_update_skill_creates_new_assignment(db_session):
    employee = Employee(
        first_name="Mo",
        last_name="Katramez",
        email="mo@siemens.de",
        department="IT",
        hire_date=date(2027,1,1),
        job_level="Senior",
    )
    proficiency_level = ProficiencyLevel(
        slug="expert",
        rank=4
    )

    db_session.add(employee)
    db_session.add(proficiency_level)

    db_session.flush()

    employee_skill = EmployeeSkillAssign(
        employee_email = employee.email,
        skill_name = "Backend",
        proficiency_level_name = proficiency_level.slug
    )

    assign_data = assign_or_update_skill(db_session, employee_skill)

    assert(assign_data.skill.name == "Backend")
    assert(assign_data.proficiency_level.slug == "expert")