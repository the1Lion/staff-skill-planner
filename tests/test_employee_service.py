
from app import employees
from app.employees.schemas import EmployeeCreate
from app.employees.service import get_all_employees, save_employees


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
