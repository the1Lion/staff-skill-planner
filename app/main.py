from fastapi import FastAPI

from app.core.database import Base, engine
from app.employees import models as employee_models  # noqa: F401  (registers the table with Base)
from app.employees.router import router as employees_router
from app.onboarding import models as onboarding_models  # noqa: F401  (registers the table with Base)
from app.onboarding.router import router as onboarding_router
from app.skills import models as skill_models  # noqa: F401  (registers the table with Base)
from app.skills.router import router as skills_router

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(employees_router)
app.include_router(skills_router)
app.include_router(onboarding_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
async def health():
    return {"status": "healthy"}


