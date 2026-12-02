from sqlalchemy import CheckConstraint, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.employees.models import Employee  # noqa: F401 (for type checking only)

# 2. skills
# Column	Description	Constraints
# id	Skill identifier	Primary Key
# name	Display name, any spelling	NOT NULL
# slug	Normalized lowercase identifier	NOT NULL, UNIQUE

class Skill(Base):
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    def __str__(self):
        return self.name

# 3. proficiency_levels
# Column	Description	Constraints
# id	Proficiency identifier	Primary Key
# slug	Proficiency name	NOT NULL, UNIQUE
# rank	Numeric proficiency ranking	NOT NULL, UNIQUE, CHECK (rank BETWEEN 1 AND 4)
# Proficiency levels:

# Rank	Level
# 1	beginner
# 2	intermediate
# 3	advanced
# 4	expert
# The rank is used for minimum-level skill searches. A higher rank represents a higher proficiency level.

class ProficiencyLevel(Base):
    __tablename__ = "proficiency_levels"
    __table_args__ = (
        CheckConstraint("rank BETWEEN 1 AND 4", name="check_rank_between_1_and_4"),
    )   
    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    rank: Mapped[int] = mapped_column(nullable=False, unique=True)

    def __str__(self):
        return self.slug


# 4. employee_skills
# Column	Description	Constraints
# employee_id	Reference to employee	Primary Key (composite), Foreign Key
# skill_id	Reference to skill	Primary Key (composite), Foreign Key
# proficiency_level_id	Reference to proficiency level	NOT NULL, Foreign Key
# Composite Primary Key: (employee_id, skill_id).

class EmployeeSkill(Base):
    __tablename__ = "employee_skills"

    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id", ondelete="CASCADE"), primary_key=True)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id", ondelete="CASCADE"), primary_key=True)
    proficiency_level_id: Mapped[int] = mapped_column(ForeignKey("proficiency_levels.id"), nullable=False)

    # Relationships
    employee: Mapped["Employee"] = relationship("Employee", back_populates="employee_skills")
    skill: Mapped["Skill"] = relationship("Skill")
    proficiency_level: Mapped["ProficiencyLevel"] = relationship("ProficiencyLevel")
