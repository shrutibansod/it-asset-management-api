from tests.helpers import ASSETS_URL, asset_payload, create_asset


# 1
def test_create_asset(client):
    response = client.post(ASSETS_URL, json=asset_payload())

    assert response.status_code == 201

    data = response.json()

    assert data["asset_name"] == "Dell Latitude 5450"
    assert data["asset_type"] == "Laptop"
    assert data["serial_number"] == "DELL-2026-001"
    assert data["status"] == "AVAILABLE"
    assert "id" in data
    assert "created_at" in data


# 2
def test_duplicate_asset_serial_number(client):
    create_asset(client, serial_number="DELL-001")

    response = client.post(ASSETS_URL, json=asset_payload(serial_number="DELL-001"))

    assert response.status_code == 409


# 3
def test_update_asset_with_duplicate_serial_number(client):
    first_asset = create_asset(client, serial_number="DELL-001")
    create_asset(client, serial_number="DELL-002")

    response = client.put(
        f"{ASSETS_URL}/{first_asset['id']}",
        json=asset_payload(
            serial_number="DELL-002",
            asset_name="Updated Dell Laptop",
            purchase_date="2026-11-20"
        )
    )

    assert response.status_code == 409


# 4
def test_invalid_asset_status_transition(client):
    asset = create_asset(client)

    response = client.patch(
        f"{ASSETS_URL}/{asset['id']}/status",
        json={"status": "ASSIGNED"}
    )

    assert response.status_code == 409


# 5
def test_delete_asset(client):
    asset = create_asset(client)

    response = client.delete(f"{ASSETS_URL}/{asset['id']}")

    assert response.status_code == 204
    assert response.content == b""

    get_response = client.get(f"{ASSETS_URL}/{asset['id']}")

    assert get_response.status_code == 404
