import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.employees.models import Base
from app.onboarding import models as onboarding_models  # noqa: F401  (registers the table with Base)
from app.skills import models as skills_models  # noqa: F401  (registers the table with Base)


@pytest.fixture(scope="session")
def db_engine():
    # Create the SQLite in-memory engine once per test session
    engine = create_engine("sqlite:///:memory:")
    yield engine
    engine.dispose()

@pytest.fixture
def db_session(db_engine):
    # Create all tables fresh before each test
    Base.metadata.create_all(bind=db_engine)
    SessionLocal = sessionmaker(bind=db_engine)
    session = SessionLocal()

    yield session  # Provide the session to the test

    # Teardown: close session and drop all tables for a clean slate
    session.close()
    Base.metadata.drop_all(bind=db_engine)
