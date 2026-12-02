import csv, io
from pydantic import ValidationError
from app.employees.schemas import EmployeeCreate

def parse_employee_csv(content: str) -> tuple[list[EmployeeCreate], list[dict]]:
    """
    Parses a CSV string containing employee data.

    Returns a tuple of two lists:
    1. The valid employees as EmployeeCreate objects.
    2. The invalid rows. Each entry has the row number and the reason.

    The header is row 1, so the first data row is row 2.
    If an email appears twice in the file, the first row is kept and
    the later rows are reported as errors.
    """
    employees = []
    validation_errors = []
    emails = set()  # to track unique emails

    reader = csv.DictReader(io.StringIO(content))

    # check if the header is correct
    required_columns = {"first_name", "last_name", "email", "department", "hire_date"}
    if reader.fieldnames:
        missing_columns = required_columns - set(reader.fieldnames)
        if missing_columns:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing_columns))}")
    else:
        raise ValueError("CSV content is empty or malformed.")

    for row_number, row in enumerate(reader, start=2):
        # strip whitespace from each field value
        row = {key: value.strip() if isinstance(value, str) else value for key, value in row.items()}
        if not row.get("job_level"):
            row["job_level"] = None  # set job_level to None if it's empty

        try:
            employee = EmployeeCreate(**row)
            if employee.email.lower() in emails:
                validation_errors.append({"row": row_number, "error": "duplicate email in file"})
                continue  # skip adding this employee to the listt
            employees.append(employee)
            emails.add(employee.email.lower())
        except ValidationError as e:
            messages = []

            # Add row number to the error message for better context
            for error in e.errors():
                field_name = error['loc'][0] if error['loc'] else 'Unknown'
                text = f"{field_name}: {error['msg']}"
                messages.append(text)

            validation_errors.append({"row": row_number, "error": "; ".join(messages)})

    return employees, validation_errors

