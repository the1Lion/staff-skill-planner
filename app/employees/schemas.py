from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr

from app.skills.schemas import EmployeeSkillRead


class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    hire_date: date
    job_level: str | None = None

class EmployeeRead(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    hire_date: date
    job_level: str | None
    employee_skills: list[EmployeeSkillRead]

    model_config = ConfigDict(from_attributes=True)
