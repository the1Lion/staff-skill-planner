from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.employees.schemas import EmployeeRead
from app.employees.service import parse_employee_csv, save_employees, get_all_employees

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