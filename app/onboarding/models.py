from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.employees.models import Employee


# 5. onboardings
# Column	Description	Constraints
# id	Onboarding identifier	Primary Key
# employee_id	Reference to employee	NOT NULL, Foreign Key
# status	Onboarding status	NOT NULL
# error_message	Error description	Nullable
# created_at	Creation timestamp	NOT NULL
# updated_at	Last update timestamp	NOT NULL

class Onboarding(Base):
    __tablename__ = "onboardings"

    id: Mapped[int] = mapped_column(primary_key=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id", ondelete="CASCADE"), nullable=False)
    status: Mapped[str] = mapped_column(String(100), nullable=False)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False,)

    employee: Mapped["Employee"] = relationship(back_populates="onboardings")
    steps: Mapped[list["OnboardingStep"]] = relationship(back_populates="onboarding", cascade="all, delete-orphan")

    def __str__(self) -> str: return f"Onboarding(id={self.id}, employee_id={self.employee_id}, status={self.status})"


# 6. onboarding_steps
# Column	Description	Constraints
# id	Step identifier	Primary Key
# onboarding_id	Reference to onboarding	NOT NULL, Foreign Key
# step_name	Name of onboarding step	NOT NULL
# status	Step status	NOT NULL
# started_at	Step start timestamp	Nullable
# finished_at	Step completion timestamp	Nullable
class OnboardingStep(Base):
    __tablename__ = "onboarding_steps"

    id: Mapped[int] = mapped_column(primary_key=True)
    onboarding_id: Mapped[int] = mapped_column(ForeignKey("onboardings.id", ondelete="CASCADE"), nullable=False)
    step_name: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(100), nullable=False)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    onboarding: Mapped["Onboarding"] = relationship(back_populates="steps")

    def __str__(self) -> str: return f"OnboardingStep(id={self.id}, onboarding_id={self.onboarding_id}, step_name={self.step_name}, status={self.status})"

