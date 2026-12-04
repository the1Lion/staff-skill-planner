from typing import Literal

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.employees.schemas import EmployeeRead
from app.employees.service import get_all_employees, parse_employee_csv, save_employees
from app.skills.service import search_employees_by_skill

router = APIRouter(prefix="/employees", tags=["employees"])

@router.post("/import")
def import_employees(file: UploadFile = File(...), db: Session = Depends(get_db)):
    try:
        content = file.file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File is not valid UTF-8")

    try:
        employees, validation_errors = parse_employee_csv(content)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    saved, skipped_existing = save_employees(db, employees)

    return {
        "imported": len(saved),
        "invalid_rows": validation_errors,
        "skipped_existing": skipped_existing
    }

@router.get("/", response_model=list[EmployeeRead])
def get_employees(db: Session = Depends(get_db)):
    return get_all_employees(db)

@router.get("/search", response_model=list[EmployeeRead])
def search_employee_by_skill_name(skill_name: str, proficiency_level_name: Literal["beginner","intermediate", "advanced", "expert"], db: Session = Depends(get_db)):
    try:
        return search_employees_by_skill(db, skill_name, proficiency_level_name)   
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))