from datetime import date

from app.employees.models import Employee
from app.employees.schemas import EmployeeCreate
from app.employees.service import get_all_employees, save_employees
from app.skills.models import EmployeeSkill, ProficiencyLevel, Skill


def test_save_employees_persists_employee(db_session):
    employee = EmployeeCreate(
        first_name="Mo",
        last_name="Katramez",
        email="mo@siemens.de",
        department="IT",
        hire_date="2027-01-01",
        job_level="Senior",
    )

    save_employees(db_session, [employee])

    employees = get_all_employees(db_session)

    assert len(employees) == 1

    saved_employee = employees[0]
    assert saved_employee.first_name == employee.first_name
    assert saved_employee.last_name == employee.last_name
    assert saved_employee.email == employee.email
    assert saved_employee.department == employee.department
    assert saved_employee.hire_date == employee.hire_date
    assert saved_employee.job_level == employee.job_level


def test_get_all_employees_returns_empty_list_when_database_is_empty(db_session):
    employees = get_all_employees(db_session)

    assert employees == []


def test_save_employees_normalizes_email_to_lowercase(db_session):
    employee = EmployeeCreate(
        first_name="Mo",
        last_name="Katramez",
        email="MO@Siemens.DE",
        department="IT",
        hire_date="2027-01-01",
        job_level="Senior",
    )

    save_employees(db_session, [employee])

    employees = get_all_employees(db_session)

    assert len(employees) == 1
    assert employees[0].email == "mo@siemens.de"

def test_get_all_employees_returns_employee_with_skills(db_session):
    employee = Employee(
        first_name="Mo",
        last_name="Katramez",
        email="MO@Siemens.DE",
        department="IT",
        hire_date=date(2027,1,1),
        job_level="Senior",
    )

    skill = Skill(
        name="Backend",
        slug="backend"
    )
    proficiency_level = ProficiencyLevel(
        slug="expert",
        rank=4
    )

    db_session.add(employee)
    db_session.add(skill)
    db_session.add(proficiency_level)

    db_session.flush()

    employee_skill = EmployeeSkill(
        employee_id = employee.id,
        skill_id = skill.id,
        proficiency_level_id = proficiency_level.id
    )
    db_session.add(employee_skill)

    db_session.commit()

    employees = get_all_employees(db_session)

    assert(len(employees) == 1)
    assert(len(employees[0].employee_skills) == 1)
    assert(employees[0].employee_skills[0].skill.name == "Backend")
    assert(employees[0].employee_skills[0].proficiency_level.slug == "expert")
