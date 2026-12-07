import pytest
from sqlalchemy.exc import IntegrityError

from app.models import Employee
from tests.conftest import TestingSessionLocal
from tests.helpers import EMPLOYEES_URL, create_employee, employee_payload


# 1
def test_create_employee(client):
    response = client.post(
        EMPLOYEES_URL,
        json=employee_payload(email="John@Company.COM")
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "John Smith"
    assert data["email"] == "john@company.com"
    assert data["department"] == "Engineering"
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data


# 2
def test_update_employee(client):
    employee = create_employee(client)

    update_response = client.put(
        f"{EMPLOYEES_URL}/{employee['id']}",
        json=employee_payload(department="Software Engineering")
    )

    assert update_response.status_code == 200
    assert update_response.json()["department"] == "Software Engineering"


# 3
def test_deactivate_employee_twice(client):
    employee = create_employee(client)
    client.patch(f"{EMPLOYEES_URL}/{employee['id']}/deactivate")

    response = client.patch(f"{EMPLOYEES_URL}/{employee['id']}/deactivate")

    assert response.status_code == 409


# 4
def test_duplicate_email_with_different_case_is_rejected(client):
    create_employee(client, email="ann@company.com")

    response = client.post(
        EMPLOYEES_URL,
        json=employee_payload(email="ANN@company.com", department="Finance")
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "An employee with this email already exists"


# 5
def test_update_to_another_employees_email_with_different_case_is_rejected(client):
    create_employee(client, email="ann@company.com")
    second = create_employee(client, email="bob@company.com", name="Bob Ray")

    response = client.put(
        f"{EMPLOYEES_URL}/{second['id']}",
        json=employee_payload(email="Ann@Company.com", name="Bob Ray")
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "This email is already used by another employee"