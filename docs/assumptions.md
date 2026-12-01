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

The import follows an ETL process: extract, transform and load.

Problems in the CSV file are handled before the data is saved. This includes empty values and wrong values, for example a number in a text field. Empty values are replaced with the system's default values. Wrong values are caught and corrected, or replaced with a default value instead.

## 6. Skills and proficiency levels

Skills and proficiency levels are not part of the CSV file. They are assigned to an employee through separate API endpoints after the employee has been imported.