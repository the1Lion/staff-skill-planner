from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr


class OnboardingStart(BaseModel):
    employee_email: EmailStr
    fail_at_step: Literal["local_registration", "it_provisioning", "access_assignment"] | None = None

class OnboardingStepRead(BaseModel):
    step_name: str
    status: str
    started_at: datetime | None
    finished_at: datetime | None
    
    model_config = ConfigDict(from_attributes=True)

class OnboardingRead(BaseModel):
    id: int
    employee_id: int
    status: str
    error_message: str | None
    steps: list[OnboardingStepRead]

    model_config = ConfigDict(from_attributes=True)

