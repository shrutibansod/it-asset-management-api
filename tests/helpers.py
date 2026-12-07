EMPLOYEES_URL = "/api/v1/employees"
ASSETS_URL = "/api/v1/assets"
ASSIGNMENTS_URL = "/api/v1/assignments"

NONEXISTENT_ID = 9999

DEFAULT_ASSIGNMENT_NOTES = "Assigned for development work"


def employee_payload(
    email="john@company.com",
    name="John Smith",
    department="Engineering"
):
    return {"name": name, "email": email, "department": department}


def asset_payload(
    serial_number="DELL-2026-001",
    asset_name="Dell Latitude 5450",
    asset_type="Laptop",
    purchase_date="2026-11-15"
):
    return {
        "asset_name": asset_name,
        "asset_type": asset_type,
        "serial_number": serial_number,
        "purchase_date": purchase_date
    }


def assignment_payload(employee_id, asset_id, notes=DEFAULT_ASSIGNMENT_NOTES):
    return {"employee_id": employee_id, "asset_id": asset_id, "notes": notes}


def create_employee(client, **fields):
    response = client.post(EMPLOYEES_URL, json=employee_payload(**fields))
    assert response.status_code == 201, response.text
    return response.json()


def create_asset(client, **fields):
    response = client.post(ASSETS_URL, json=asset_payload(**fields))
    assert response.status_code == 201, response.text
    return response.json()


def create_assignment(client, employee_id, asset_id):
    response = client.post(
        ASSIGNMENTS_URL,
        json=assignment_payload(employee_id, asset_id)
    )
    assert response.status_code == 201, response.text
    return response.json()
