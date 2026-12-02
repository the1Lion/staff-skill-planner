from fastapi import FastAPI
from app.core.database import Base, engine
from app.employees.router import router as employees_router
from app.employees import models # noqa: F401  (registers the table with Base)

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(employees_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
async def health():
    return {"status": "healthy"}


