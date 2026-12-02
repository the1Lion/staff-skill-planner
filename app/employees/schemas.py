from datetime import date
from pydantic import BaseModel, EmailStr, ConfigDict

class SkillRead(BaseModel):
    id: int
    name: str
    slug: str

    model_config = ConfigDict(from_attributes=True)
class ProficiencyLevelRead(BaseModel):
    id: int
    slug: str
    rank: int

    model_config = ConfigDict(from_attributes=True)
    
class EmployeeSkillRead(BaseModel):
    skill_id: int
    skill: SkillRead
    proficiency_level: ProficiencyLevelRead

    model_config = ConfigDict(from_attributes=True)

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
