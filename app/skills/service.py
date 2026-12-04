
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.employees.models import Employee
from app.employees.service import get_employee_by_email
from app.skills.models import EmployeeSkill, ProficiencyLevel, Skill
from app.skills.schemas import EmployeeSkillAssign


def get_or_create_skill(db: Session, skill_name: str) -> Skill:
    """ 
    Get a skill if exist if not saves it to the database a name is required.
    
    Return skill
    """
    skill_slug = skill_name.strip().lower()

    skill = db.scalar(select(Skill).where(skill_slug == Skill.slug))
    if skill is None:
        new_skill = Skill(
            name=skill_name,
            slug=skill_slug,
        )
        db.add(new_skill)
        db.flush()
        return new_skill
    
    return skill

def get_proficiency_level_by_name(db: Session, level_name: str) -> ProficiencyLevel:
    """ 
    Get a proficiency level by name from the database.

    Return proficiency level
    """
    normalized_proficiency_level_name = level_name.strip().lower()
    proficiency_level = db.scalar(select(ProficiencyLevel).where(normalized_proficiency_level_name == ProficiencyLevel.slug))
    if proficiency_level is None:
        raise ValueError(f"This proficiency level: {level_name} not found!")
    return proficiency_level

def assign_or_update_skill(db: Session, employee_skill_assign: EmployeeSkillAssign) -> EmployeeSkill:
    """ 
    Assign a skill to an employee, if exisit then update the level

    Return the new EmployeeSkill obj or update the old one. Raise a ValueError when the employee 
    or the proficiency level dose not exist.
    """
    employee = get_employee_by_email(db, employee_skill_assign.employee_email)
    proficiency_level = get_proficiency_level_by_name(db, employee_skill_assign.proficiency_level_name)
    skill = get_or_create_skill(db, employee_skill_assign.skill_name)

    employee_skill = db.scalar(select(EmployeeSkill).where(EmployeeSkill.employee_id == employee.id).where(EmployeeSkill.skill_id == skill.id))
    if employee_skill is None:
        new_employee_skill = EmployeeSkill(
            employee_id = employee.id,
            skill_id = skill.id,
            proficiency_level_id = proficiency_level.id
        )
        db.add(new_employee_skill)
        db.commit()
        return new_employee_skill

    employee_skill.proficiency_level = proficiency_level
    db.commit()
    return employee_skill


def search_employees_by_skill(db: Session, skill_name: str, proficiency_level_name: str) -> list[Employee]:
    """
    Search employee by a skill

    Return a list of all employees with same skill_name and with same or above proficiency_level_name
    """

    skill_slug = skill_name.strip().lower()
    employee_level_rank = get_proficiency_level_by_name(db, proficiency_level_name).rank

    employees = db.scalars(select(Employee).join(EmployeeSkill).join(Skill).join(ProficiencyLevel).where(Skill.slug == skill_slug, ProficiencyLevel.rank >= employee_level_rank)).all()
    return employees