# Commands

## Docker

Build image:

```bash
docker build -t staff-skill-planner .
```

Run container and delete if exist:

```bash
docker run --rm -p 8000:8000 staff-skill-planner
```

## Pytests

Run all tests or a test file:

```bash
uv run pytest -v
uv run pytest tests/test_employee_service.py -v
```

## UV

Run app local:

```bash
uv run uvicorn app.main:app --reload
```

## Seed

Run Seed: the server should be up and running befor the seed run. 
The seed creates the four proficiency levels: beginner, intermediate, advanced, and expert. It also creates a demo employee and assigns two skills to them: Python at the advanced level and SQLAlchemy at the intermediate level.

```bash
uv run python -m app.core.seed 
```

## Git

```bash
git add FileName
git commit -m ""
git push
```