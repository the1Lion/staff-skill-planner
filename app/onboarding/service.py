from sqlalchemy.orm import Session
from sqlalchemy import select
from app.onboarding.schemas import OnboardingStart
from app.employees.service import get_employee_by_email
from app.onboarding.models import Onboarding, OnboardingStep
from datetime import datetime, timezone



STATUS_PENDING = "pending"
STATUS_COMPLETED = "completed"
STATUS_FAILED = "failed"
STATUS_ROLLED_BACK = "rolled_back"

STEP_LOCAL_REGISTRATION = "local_registration"
STEP_IT_PROVISIONING = "it_provisioning"
STEP_ACCESS_ASSIGNMENT = "access_assignment"

STEPS = [STEP_LOCAL_REGISTRATION, STEP_IT_PROVISIONING, STEP_ACCESS_ASSIGNMENT]

def simulate_step(step_name: str, fail_at_step: str | None):
    """
    Simulates a step and raises an error if it is the step that should fail. 
    It does not call any real system, it only simulates.
    """
    if step_name == fail_at_step:
        raise RuntimeError(f"The Step {step_name} failed!")

def undo_step(step_name: str):
    """
    Undo a specific step. In a real scenario as example an account wil be deleted.
    """
    pass

def start_onboarding(db: Session, onboarding_start: OnboardingStart) -> Onboarding:
    """
    Start the workflow and save the completed steps but rollback the whole onboarding workflow if at least a step failed.  
    """
    completed_steps = []

    employee = get_employee_by_email(db, onboarding_start.employee_email)
    completed_onboarding = db.scalar(select(Onboarding).where(Onboarding.employee_id == employee.id, Onboarding.status == STATUS_COMPLETED))
    if completed_onboarding is not None:
        return completed_onboarding
    
    onboarding = Onboarding(employee_id = employee.id, status = STATUS_PENDING)
    db.add(onboarding)

    for step in STEPS:
        onboarding_step = OnboardingStep(step_name = step, status = STATUS_PENDING, onboarding = onboarding)
        db.add(onboarding_step)

    db.flush()

    try:
        for step in onboarding.steps:
            step.started_at = datetime.now(timezone.utc)
            simulate_step(step.step_name, onboarding_start.fail_at_step)
            step.status = STATUS_COMPLETED
            step.finished_at = datetime.now(timezone.utc)
            completed_steps.append(step)
        onboarding.status = STATUS_COMPLETED
    except RuntimeError as e:
        step.status = STATUS_FAILED
        step.finished_at = datetime.now(timezone.utc)

        for done_step in reversed(completed_steps):
            undo_step(done_step.step_name)
            done_step.status = STATUS_ROLLED_BACK

        onboarding.status = STATUS_ROLLED_BACK
        onboarding.error_message = str(e)

    db.commit()
    return onboarding