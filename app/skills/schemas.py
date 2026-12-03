from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Literal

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
   
class EmployeeSkillAssign(BaseModel):
    employee_email: EmailStr
    skill_name: str
    proficiency_level_name: Literal["beginner","intermediate", "advanced", "expert"]

class EmployeeSkillRead(BaseModel):
    skill_id: int
    skill: SkillRead
    proficiency_level: ProficiencyLevelRead

    model_config = ConfigDict(from_attributes=True)
