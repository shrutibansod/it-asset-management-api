import pytest

from tests.helpers import (
    ASSETS_URL,
    ASSIGNMENTS_URL,
    DEFAULT_ASSIGNMENT_NOTES,
    EMPLOYEES_URL,
    assignment_payload,
    create_asset,
    create_assignment,
    create_employee
)


def make_asset_unavailable(client, asset_id, status):
    # ASSIGNED can only be reached by assigning the asset, not via the status endpoint
    if status == "ASSIGNED":
        other = create_employee(client, email="jane@company.com", name="Jane Doe")
        create_assignment(client, other["id"], asset_id)
        return

    response = client.patch(f"{ASSETS_URL}/{asset_id}/status", json={"status": status})
    assert response.status_code == 200, response.text


# 1
def test_assign_asset(client):
    employee = create_employee(client)
    asset = create_asset(client)

    response = client.post(
        ASSIGNMENTS_URL,
        json=assignment_payload(employee["id"], asset["id"])
    )

    assert response.status_code == 201

    data = response.json()

    assert data["employee_id"] == employee["id"]
    assert data["asset_id"] == asset["id"]
    assert data["returned_at"] is None
    assert data["notes"] == DEFAULT_ASSIGNMENT_NOTES


# 2
def test_assign_to_inactive_employee(client):
    employee = create_employee(client)
    asset = create_asset(client)

    deactivate_response = client.patch(
        f"{EMPLOYEES_URL}/{employee['id']}/deactivate"
    )

    assert deactivate_response.status_code == 200

    response = client.post(
        ASSIGNMENTS_URL,
        json=assignment_payload(employee["id"], asset["id"])
    )

    assert response.status_code == 409


# 3
@pytest.mark.parametrize("unavailable_status", ["ASSIGNED", "MAINTENANCE", "RETIRED"])
def test_cannot_assign_unavailable_asset(client, unavailable_status):
    employee = create_employee(client)
    asset = create_asset(client)
    make_asset_unavailable(client, asset["id"], unavailable_status)

    response = client.post(
        ASSIGNMENTS_URL,
        json=assignment_payload(employee["id"], asset["id"])
    )

    assert response.status_code == 409


# 4
def test_return_asset(client):
    employee = create_employee(client)
    asset = create_asset(client)
    assignment = create_assignment(client, employee["id"], asset["id"])

    response = client.patch(
        f"{ASSIGNMENTS_URL}/{assignment['id']}/return",
        json={"notes": "Laptop returned in good condition"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["returned_at"] is not None
    assert DEFAULT_ASSIGNMENT_NOTES in data["notes"]
    assert "Laptop returned in good condition" in data["notes"]

    asset_response = client.get(f"{ASSETS_URL}/{asset['id']}")

    assert asset_response.status_code == 200
    assert asset_response.json()["status"] == "AVAILABLE"


# 5
def test_return_asset_twice(client):
    employee = create_employee(client)
    asset = create_asset(client)
    assignment = create_assignment(client, employee["id"], asset["id"])

    first_return = client.patch(
        f"{ASSIGNMENTS_URL}/{assignment['id']}/return",
        json={"notes": "First return"}
    )

    assert first_return.status_code == 200

    second_return = client.patch(
        f"{ASSIGNMENTS_URL}/{assignment['id']}/return",
        json={"notes": "Second return"}
    )

    assert second_return.status_code == 409


# 6
def test_cannot_deactivate_employee_with_assigned_assets(client):
    employee = create_employee(client)
    asset = create_asset(client)
    assignment = create_assignment(client, employee["id"], asset["id"])

    blocked = client.patch(f"{EMPLOYEES_URL}/{employee['id']}/deactivate")

    assert blocked.status_code == 409
    assert blocked.json()["detail"] == (
        "Employee still has assigned assets; return them before deactivating"
    )
    assert client.get(f"{EMPLOYEES_URL}/{employee['id']}").json()["is_active"] is True

    client.patch(f"{ASSIGNMENTS_URL}/{assignment['id']}/return")
    allowed = client.patch(f"{EMPLOYEES_URL}/{employee['id']}/deactivate")

    assert allowed.status_code == 200
    assert allowed.json()["is_active"] is False


# 7
def test_return_asset_without_request_body(client):
    employee = create_employee(client)
    asset = create_asset(client)
    assignment = create_assignment(client, employee["id"], asset["id"])

    response = client.patch(f"{ASSIGNMENTS_URL}/{assignment['id']}/return")

    assert response.status_code == 200
    assert response.json()["returned_at"] is not None
    assert response.json()["notes"] == DEFAULT_ASSIGNMENT_NOTES
    assert client.get(f"{ASSETS_URL}/{asset['id']}").json()["status"] == "AVAILABLE"
