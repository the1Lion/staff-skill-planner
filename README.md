# staff-skill-planner

[![CI](https://github.com/the1Lion/staff-skill-planner/actions/workflows/ci.yml/badge.svg)](https://github.com/the1Lion/staff-skill-planner/actions/workflows/ci.yml)

This tool is my solution to the Siemens Take-Home Assignment, "Case Study: Staff & Skill Planning Tool".

The tool can perform several tasks, such as importing employees from a CSV file and saving them to the database. It can also assign skills and proficiency levels to employees. Additionally, we can retrieve all employees or search for a specific employee with a specific skill and proficiency level. The tool can also start a multi-step onboarding workflow that is rolled back if an error occurs.

## Tech Stack

Python 3.12, FastAPI, SQLAlchemy, SQLite, uv, Docker

## Start the Tool

### local

To start the tool locally:

```bash
uv run uvicorn app.main:app --reload
```

To run the seed script locally, the server must have been started at least once so the database tables exist:

```bash
uv run python -m app.core.seed
```

### docker

To start the tool with Docker, first build the image:

```bash
docker build -t staff-skill-planner .
```

Then run the container:

```bash
docker run --rm --name staff-skill-planner -p 8000:8000 staff-skill-planner
```

To run the seed inside the container (optional):

```bash
docker exec staff-skill-planner uv run --no-dev python -m app.core.seed
```

For more commands, including how to run tests, see `docs/commands.md`.

## Tests and CI

I have written several tests to verify the business logic in the services and prevent errors during real-world usage.

I have also created a CI workflow in `.github/workflows/ci.yml`. It is a simple job with several steps that install the necessary packages for the tool and run the pytest suite to make sure everything works correctly.

To learn how to run the tests locally, see the commands documented in `docs/commands.md`.

I also use Ruff to check the code for linting issues, with the linting rules defined in `pyproject.toml`.

## API Endpoints

Start the tool and open `/docs` to see the Swagger UI, which displays all API endpoints and their schemas.

The main endpoints cover the following tasks:

- **Import:** Import employees from a CSV file.
- **Employee list:** Retrieve all employees.
- **Search:** Search for employees by skill and minimum proficiency level.
- **Assign skill:** Assign a skill and proficiency level to an employee.
- **Start onboarding:** Start a multi-step onboarding workflow.

## Decisions

The initial data model plan is documented in `docs/data-model.md`.

For more information about the decisions I made and the reasons behind them, see `docs/assumptions.md`. This includes decisions such as why I remove leading and trailing whitespace from skill names before saving them and why I decided to use SQLite.

## Future Work

If I had more time, I would add more tests and endpoints for additional use cases, such as importing the associations between employees, skills, and proficiency levels from a CSV file.

I would also create real onboarding scenarios instead of using only dummy steps. Additionally, I would implement the ability to roll back a specific step.

### CD

As a next step, I plan to automatically build the Docker image and publish it to a container registry after the tests pass.

## AI Use

In this project, I used AI tools as helpful assistants for initial research and conception, correcting the English descriptions in my Markdown files, and understanding code errors.