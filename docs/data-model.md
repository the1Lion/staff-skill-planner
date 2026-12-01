# Data Model

SQLite, six tables, with foreign key checks enabled on every connection.

## Entity Relationship Diagram

```mermaid
erDiagram
    employees ||--o{ employee_skills : has
    skills ||--o{ employee_skills : "is assigned in"
    proficiency_levels ||--o{ employee_skills : "rates"
    employees ||--o{ onboardings : has
    onboardings ||--o{ onboarding_steps : contains

    employees {
        int id PK
        string first_name
        string last_name
        string email UK
        string department
        date hire_date
        string job_level "nullable"
    }

    skills {
        int id PK
        string name
        string slug UK
    }

    proficiency_levels {
        int id PK
        string slug UK "beginner, intermediate, advanced, expert"
        int rank UK "1 to 4"
    }

    employee_skills {
        int employee_id PK, FK
        int skill_id PK, FK
        int proficiency_level_id FK
    }

    onboardings {
        int id PK
        int employee_id FK
        string status "pending, completed, failed, rolled_back"
        string error_message "nullable"
        datetime created_at
        datetime updated_at
    }

    onboarding_steps {
        int id PK
        int onboarding_id FK
        string step_name
        string status "pending, completed, failed, rolled_back"
        datetime started_at
        datetime finished_at
    }
```

## Table Definitions

### 1. employees

| Column | Description | Constraints |
|---|---|---|
| `id` | Employee identifier | Primary Key |
| `first_name` | First name | NOT NULL |
| `last_name` | Last name | NOT NULL |
| `email` | Employee email address | NOT NULL, UNIQUE |
| `department` | Employee department | NOT NULL |
| `hire_date` | Employment start date | NOT NULL, DATE |
| `job_level` | Employee job level | Nullable |

### 2. skills

| Column | Description | Constraints |
|---|---|---|
| `id` | Skill identifier | Primary Key |
| `name` | Display name, any spelling | NOT NULL |
| `slug` | Normalized lowercase identifier | NOT NULL, UNIQUE |

### 3. proficiency_levels

| Column | Description | Constraints |
|---|---|---|
| `id` | Proficiency identifier | Primary Key |
| `slug` | Proficiency name | NOT NULL, UNIQUE |
| `rank` | Numeric proficiency ranking | NOT NULL, UNIQUE, CHECK (rank BETWEEN 1 AND 4) |

Proficiency levels:

| Rank | Level |
|---|---|
| 1 | beginner |
| 2 | intermediate |
| 3 | advanced |
| 4 | expert |

The rank is used for minimum-level skill searches. A higher rank represents a higher proficiency level.

### 4. employee_skills

| Column | Description | Constraints |
|---|---|---|
| `employee_id` | Reference to employee | Primary Key (composite), Foreign Key |
| `skill_id` | Reference to skill | Primary Key (composite), Foreign Key |
| `proficiency_level_id` | Reference to proficiency level | NOT NULL, Foreign Key |

**Composite Primary Key:** (`employee_id`, `skill_id`).

An employee can have exactly one proficiency level per skill. Assigning the same skill again updates the existing proficiency level.

### 5. onboardings

| Column | Description | Constraints |
|---|---|---|
| `id` | Onboarding identifier | Primary Key |
| `employee_id` | Reference to employee | NOT NULL, Foreign Key |
| `status` | Onboarding status | NOT NULL |
| `error_message` | Error description | Nullable |
| `created_at` | Creation timestamp | NOT NULL |
| `updated_at` | Last update timestamp | NOT NULL |

### 6. onboarding_steps

| Column | Description | Constraints |
|---|---|---|
| `id` | Step identifier | Primary Key |
| `onboarding_id` | Reference to onboarding | NOT NULL, Foreign Key |
| `step_name` | Name of onboarding step | NOT NULL |
| `status` | Step status | NOT NULL |
| `started_at` | Step start timestamp | Nullable |
| `finished_at` | Step completion timestamp | Nullable |

Example steps:
- Local registration
- IT provisioning
- Access assignment

## Status Definitions

Both `onboardings` and `onboarding_steps` use the following statuses:

| Status | Description |
|---|---|
| `pending` | Not started yet |
| `completed` | Successfully completed |
| `failed` | Failed during processing |
| `rolled_back` | Changes have been rolled back |

**Database constraint:** Both status columns should use a SQLite `CHECK` constraint to restrict values to the four supported statuses.

```sql
status TEXT NOT NULL CHECK (
    status IN ('pending', 'completed', 'failed', 'rolled_back')
)
```

## Relationships

| Relationship | Cardinality | Description |
|---|---|---|
| employees → employee_skills | 1:N | An employee can have multiple skills |
| skills → employee_skills | 1:N | A skill can belong to multiple employees |
| proficiency_levels → employee_skills | 1:N | A proficiency level can be assigned to multiple employee skills |
| employees → onboardings | 1:N | An employee can have multiple onboardings |
| onboardings → onboarding_steps | 1:N | An onboarding has multiple steps |

## Database Constraints and Integrity

The following database-level constraints ensure data consistency:

- Primary keys uniquely identify each record.
- Employee email addresses must be unique.
- Skill slugs must be unique.
- Proficiency slugs and ranks must be unique.
- Proficiency ranks must be between 1 and 4.
- The combination of `employee_id` and `skill_id` must be unique through a composite primary key.
- Foreign key constraints ensure that referenced employees, skills, proficiency levels, and onboardings exist.
- Foreign key enforcement must be enabled for every SQLite connection using `PRAGMA foreign_keys = ON`.
- Status values are restricted to the four supported values through database-level CHECK constraints.

## Open Point

### Employee Deletion During Onboarding Rollback

If an onboarding fails and is rolled back, should the employee record be deleted or remain in the database with an error note?

Two possible approaches:

**Option A: Delete the employee**

- The employee record is deleted when onboarding fails and is rolled back.
- Associated onboarding records must also be deleted using `ON DELETE CASCADE`.
- Otherwise, the foreign key constraint from `onboardings.employee_id` would prevent deleting the employee.

**Option B: Keep the employee record**

- The employee record remains in the database.
- The onboarding record is retained as an error log.
- The failure reason can be stored in `error_message`.
- The onboarding status can be set to `failed` or `rolled_back`.

I recommend: Keeping the employee and onboarding records preserves useful debugging information and an audit trail.

**Decision:** To be finalized during Issue 14, when the onboarding workflow is implemented.