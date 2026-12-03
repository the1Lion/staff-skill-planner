from app.employees.models import Employee
from app.onboarding.schemas import OnboardingStart
from app.onboarding.service import start_onboarding
from datetime import date
from app.onboarding.service import STATUS_COMPLETED


def test_start_onboarding_completes_all_steps(db_session):
    employee = Employee(
        first_name="Mo",
        last_name="Katramez",
        email="mo@siemens.de",
        department="IT",
        hire_date=date(2027,1,1),
        job_level="Senior",
    )
    onboarding_start = OnboardingStart(
        employee_email = employee.email
    )

    db_session.add(employee)
    db_session.commit()

    onboarding = start_onboarding(db_session, onboarding_start)

    assert onboarding.status == STATUS_COMPLETED
    assert len(onboarding.steps) == 3
    for step in onboarding.steps:
        assert step.status == STATUS_COMPLETED


