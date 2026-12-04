from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.onboarding.models import Onboarding
    from app.skills.models import EmployeeSkill
class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    department: Mapped[str] = mapped_column(String(100))
    hire_date: Mapped[date] = mapped_column()
    job_level: Mapped[str | None] = mapped_column(String(50))

    employee_skills: Mapped[list["EmployeeSkill"]] = relationship("EmployeeSkill", back_populates="employee", cascade="all, delete-orphan")
    onboardings: Mapped[list["Onboarding"]] = relationship("Onboarding", back_populates="employee", cascade="all, delete-orphan")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
