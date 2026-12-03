from app.employees.models import Employee
from app.onboarding.schemas import OnboardingStart
from app.onboarding.service import start_onboarding
from datetime import date
from app.onboarding.service import STATUS_COMPLETED, STATUS_ROLLED_BACK, STATUS_FAILED, STATUS_PENDING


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


def test_start_onboarding_rolls_back_on_failure(db_session):
    employee = Employee(
        first_name="Mo",
        last_name="Katramez",
        email="mo@siemens.de",
        department="IT",
        hire_date=date(2027,1,1),
        job_level="Senior",
    )
    onboarding_start = OnboardingStart(
        employee_email = employee.email,
        fail_at_step = "it_provisioning"
    )

    db_session.add(employee)
    db_session.commit()

    onboarding = start_onboarding(db_session, onboarding_start)

    assert onboarding.status == STATUS_ROLLED_BACK
    assert onboarding.error_message is not None
    assert len(onboarding.steps) == 3
    assert onboarding.steps[0].status == STATUS_ROLLED_BACK
    assert onboarding.steps[1].status == STATUS_FAILED
    assert onboarding.steps[2].status == STATUS_PENDING
