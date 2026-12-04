from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.skills.schemas import EmployeeSkillAssign, EmployeeSkillRead
from app.skills.service import assign_or_update_skill

router = APIRouter(prefix="/skills", tags=["skills"])

@router.post("/assign", response_model=EmployeeSkillRead)
def assign_skill(employee_skill_assign: EmployeeSkillAssign, db: Session = Depends(get_db)):
    try:
        return assign_or_update_skill(db, employee_skill_assign)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))