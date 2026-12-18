
def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to MediCore-AI API",
        "status": "running"
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "application": "MediCore-AI",
        "version": "0.1.0"
    }


def test_create_patient(client):
    patient_data = {
        "patient_code": "SYN-TEST-001",
        "full_name": "Aarav Mehta",
        "date_of_birth": "1998-05-15"
    }

    response = client.post("/api/v1/patients", json=patient_data)

    assert response.status_code == 201
    assert response.json()["patient_code"] == "SYN-TEST-001"


def test_get_all_patients(client):
    response = client.get("/api/v1/patients")

    assert response.status_code == 200
    assert response.json() == []


def test_get_patient_by_id(client):
    create_response = client.post(
        "/api/v1/patients",
        json={
            "patient_code": "SYN-TEST-002",
            "full_name": "Rohan Shah",
            "date_of_birth": "1999-08-20"
        }
    )

    patient_id = create_response.json()["id"]

    response = client.get(f"/api/v1/patients/{patient_id}")

    assert response.status_code == 200
    assert response.json()["full_name"] == "Rohan Shah"


def test_get_nonexistent_patient(client):
    response = client.get("/api/v1/patients/9999")

    assert response.status_code == 404


def test_update_patient(client):
    create_response = client.post(
        "/api/v1/patients",
        json={
            "patient_code": "SYN-TEST-003",
            "full_name": "Neha Patel",
            "date_of_birth": "1997-04-10"
        }
    )

    patient_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/patients/{patient_id}",
        json={"full_name": "Neha Patel Updated"}
    )

    assert response.status_code == 200
    assert response.json()["full_name"] == "Neha Patel Updated"


def test_delete_patient(client):
    create_response = client.post(
        "/api/v1/patients",
        json={
            "patient_code": "SYN-TEST-004",
            "full_name": "Kabir Desai",
            "date_of_birth": "1998-11-12"
        }
    )

    patient_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/patients/{patient_id}")

    assert response.status_code == 204

    response = client.get(f"/api/v1/patients/{patient_id}")

    assert response.status_code == 404


def test_create_duplicate_patient(client):
    patient_data = {
        "patient_code": "SYN-DUPLICATE-001",
        "full_name": "Aarav Mehta",
        "date_of_birth": "1998-05-15"
    }

    first_response = client.post(
        "/api/v1/patients",
        json=patient_data
    )

    second_response = client.post(
        "/api/v1/patients",
        json=patient_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_create_patient_invalid_date(client):
    patient_data = {
        "patient_code": "SYN-INVALID-001",
        "full_name": "Rohan Shah",
        "date_of_birth": "not-a-date"
    }

    response = client.post(
        "/api/v1/patients",
        json=patient_data
    )

    assert response.status_code == 422


def test_update_nonexistent_patient(client):
    response = client.put(
        "/api/v1/patients/9999",
        json={"full_name": "Updated Name"}
    )

    assert response.status_code == 404