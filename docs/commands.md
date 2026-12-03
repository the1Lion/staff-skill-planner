# Commands

## Docker

Build image:

```bash
docker build -t staff-skill-planner .
```

Run container with specific name and delete it when it stops:

```bash
docker run --rm --name staff-skill-planner -p 8000:8000 staff-skill-planner

```

Run seed inside container:

```bash
docker exec staff-skill-planner uv run --no-dev python -m app.core.seed
```

## Tests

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

Run Seed: the server must have been started at least once, so the tables exist before the seed runs.
The seed creates the four proficiency levels: beginner, intermediate, advanced, and expert. It also creates demo employees and assigns skills to them.

```bash
uv run python -m app.core.seed 
```

## Git

```bash
git add FileName
git commit -m ""
git push
```