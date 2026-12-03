## 1. CSV format

The employee CSV has these columns: `first_name`, `last_name`, `email`, `department`, `hire_date` and `job_level`.

- `department` shows where the employee currently works.
- `hire_date` shows when the employee joined the team. It helps to categorize employees, for example whether someone was part of a specific project. It is a plain date without a time of day, written as year-month-day, for example 2026-12-01.
- `job_level` is optional and shows the level of the employee within the department.
- `email` is unique. It identifies an employee and lets the system check whether a record already exists in the database.

## 2. Proficiency scale

The proficiency level uses named levels instead of numbers: `beginner`, `intermediate`, `advanced` and `expert`.

Names are clearer than numbers. With a number like 1 or 5, different people understand the scale differently, for example whether 1 is the best or the worst level. The names explain the level by themselves.

## 3. Database

The project uses SQLite.

It is a small project, so a larger database like Postgres is not needed. SQLite is simple and enough for this task.

## 4. Authentication

The API has no authentication.

It is a small project, so authentication is left out on purpose. In a real environment, authentication would be added, for example at the API gateway or load balancer in front of the service.

## 5. Invalid CSV rows and values

The import follows an ETL process: extract, transform and load. Every row is validated on its own before anything is saved.

- Valid rows are imported. Invalid rows are skipped and are not corrected or filled with guessed values.
- The response contains `imported` (number of imported rows), `invalid_rows` (errors with row number and reason) and `skipped_existing` (see below). The header is row 1, so the first data row is row 2, as the user sees it in Excel.
- `job_level` is the only optional field. An empty cell becomes `null`. All other fields are required, and a missing value makes the row invalid.
- If an email appears twice in the same file, the first row is imported and the later ones are reported in `invalid_rows`.
- If an email already exists in the database, the employee is skipped and reported in `skipped_existing`. These entries contain the email and the reason, not a row number, because the check happens after the file has been parsed.
- Emails are stored in lowercase, so `Anna@firma.de` and `anna@firma.de` count as the same address.
- If a required column is missing in the header, the whole file is rejected, because no row can be valid.
  
## 6. Skills and proficiency levels

Skills and proficiency levels are not included in the CSV file. They are assigned to an employee through separate API endpoints after the employee has been imported.

### Skill slug

When a skill is assigned, the system checks whether it already exists if it does, the existing skill is returned. Otherwise, a new skill is created automatically.

The slug is generated from the skill name by converting it to lowercase and removing leading and trailing whitespace. Whitespace between words is preserved.

For example, `Machine Learning` becomes `machine learning`.

Skill names are case-insensitive when generating slugs. For example, `Python` and `python` produce the same slug and therefore refer to the same skill.

The original skill name is stored exactly as it was first entered.

## 7. Onboarding Workflow and Rollback

The onboarding holds the overall state and the error message for the whole workflow across many steps. Each step points to `onboarding_steps` and also has its own state. If one or more steps fail, we show this in the onboarding. That way, we know how to roll back (compensate) the steps so we can start over from the beginning. If the workflow succeeds, we get the onboarding from the database and return it.

- If a step fails, we roll back all steps of the workflow and set the onboarding state to `ROLLED_BACK`. We keep the error message so we can still see what went wrong and avoid the same mistake next time.
- When we retry an onboarding workflow, we create a new onboarding record and keep the old failed one as history.
- We set the state to `FAILED` if the rollback itself fails.
- We do not delete the employee during a rollback: the data stays saved, you can see what went wrong, and nothing has to be entered again.
- We only start the workflow again if it is `FAILED` or `ROLLED_BACK`.
- If the onboarding already succeeded, starting it again does nothing, returns the existing state, and we do not roll back.
- Onboarding is started by its own call for one employee, after the CSV import.
- A failure can be triggered on purpose using a field in the request, since the steps are only simulated and this lets us demonstrate the rollback.
- A failed workflow is rolled back as a whole by one function because the steps depend on each other, undoing only the steps that already ran, while the steps table leaves room to undo single steps later.
- The result of onboarding route gives the whole onboarding body back also the state and the error message if there is any and also the list of all steps each with state. like this we have a whole overview of the onboarding and of the error message if the workflow failed.

## 8. Search

- Search after skill name in backend the skill name will be converted to a slug will be lowered and the whitespaces at the beginn and end of a string will be removed, like this we can easly find the skill.
- We search in a minimal level logic that means, all ranks above the searched rank will be returend. As example who search after advanced will get the advanced and expert.