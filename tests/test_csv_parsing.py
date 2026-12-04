import pytest

from app.employees.service import parse_employee_csv

HEADER = "first_name,last_name,email,department,hire_date,job_level"
CSV_TEMPLATE = HEADER + "\n{}" 

def test_valid_rows_are_parsed():
    csv_content = CSV_TEMPLATE.format(
        "Anna,Meier,anna@firma.de,IT,2020-01-01,Senior\n"
        "Bernd,Bauer,bernd@firma.de,Marketing,2019-06-01,Junior"
    )
    employees, validation_errors = parse_employee_csv(csv_content)
    assert len(employees) == 2
    assert validation_errors == []

def test_invalid_rows_are_reported():
    csv_content = CSV_TEMPLATE.format(
        "Anna,Meier,anna@firma.de,IT,2020-01-01,Senior\n"
        "Bernd,Bauer,bernd@firma.de,Marketing,2019-06-01,Junior\n"
        "Claire,Smith,claire.firma.de,HR,2021-03-01,"  # Invalid: email has no @
    )
    employees, validation_errors = parse_employee_csv(csv_content)
    assert len(employees) == 2
    assert len(validation_errors) == 1
    assert validation_errors[0]["row"] == 4
    assert "email" in validation_errors[0]["error"]

def test_duplicate_email_in_file_is_reported():
    csv_content = CSV_TEMPLATE.format(
        "Anna,Meier,anna@firma.de,IT,2020-01-01,Senior\n"
        "Bernd,Bauer,bernd@firma.de,Marketing,2019-06-01,Junior\n"
        "Claire,Smith,ANNA@firma.de,HR,2021-03-01,Senior"  # Duplicate email
    )
    employees, validation_errors = parse_employee_csv(csv_content)
    assert len(employees) == 2
    assert len(validation_errors) == 1
    assert "duplicate" in validation_errors[0]["error"]

def test_empty_job_level_becomes_none():
    csv_content = CSV_TEMPLATE.format(
        "Anna,Meier,anna@firma.de,IT,2020-01-01,"  # Empty job_level
    )
    employees, _validation_errors = parse_employee_csv(csv_content)
    assert len(employees) == 1
    assert employees[0].job_level is None

def test_missing_required_columns_raises():
    csv_content = "first_name,last_name,department,hire_date,job_level\n" 
    with pytest.raises(ValueError) as excinfo:
        parse_employee_csv(csv_content)
    assert "email" in str(excinfo.value)