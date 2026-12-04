from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.onboarding.schemas import OnboardingRead, OnboardingStart
from app.onboarding.service import start_onboarding

router = APIRouter(prefix="/onboardings", tags=["onboardings"])

@router.post("/start", response_model=OnboardingRead)
def start_onboarding_endpoint(onboarding_start: OnboardingStart, db: Session = Depends(get_db)):
    try:
        return start_onboarding(db, onboarding_start)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))