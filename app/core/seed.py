from sqlalchemy.orm import Session
from sqlalchemy import select
from app.core.database import SessionLocal
from app.skills.models import ProficiencyLevel

def seed_proficiency_levels(db: Session):
    proficiency_ranks = db.scalars(select(ProficiencyLevel.rank)).all()
    for rank in [1, 2, 3, 4]:
        if rank not in proficiency_ranks:
            proficiency_level = ProficiencyLevel(
                slug={1: "beginner", 2: "intermediate", 3: "advanced", 4: "expert"}[rank],
                rank=rank
            )
            db.add(proficiency_level)
            print(f"Proficiency level with rank {rank} seeded successfully.")
        else:
            print(f"Proficiency level with rank {rank} already exists.")
    db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    seed_proficiency_levels(db)
    db.close()