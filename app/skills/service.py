
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.skills.models import Skill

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
    