from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def create_test_vm():
    response = client.post(
        "/api/v1/vms",
        json={
            "name": "test-vm",
            "image_id": "ubuntu",
            "flavor_id": "small",
            "network_id": "net1"
        }
    )
    return response.json()["id"]


def test_create_vm():
    response = client.post(
        "/api/v1/vms",
        json={
            "name": "vm1",
            "image_id": "ubuntu",
            "flavor_id": "small",
            "network_id": "net1"
        }
    )

    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "vm1"
    assert body["status"] == "ACTIVE"
    assert body["image_id"] == "ubuntu"
    assert body["flavor_id"] == "small"
    assert body["network_id"] == "net1"


def test_list_vms():
    create_test_vm()

    response = client.get("/api/v1/vms")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_vm():
    vm_id = create_test_vm()

    response = client.get(f"/api/v1/vms/{vm_id}")

    assert response.status_code == 200
    assert response.json()["id"] == vm_id


def test_get_missing_vm_returns_404():
    response = client.get("/api/v1/vms/missing")

    assert response.status_code == 404
    assert response.json()["detail"] == "VM not found"


def test_stop_start_and_reboot_vm():
    vm_id = create_test_vm()

    stop_response = client.post(f"/api/v1/vms/{vm_id}/stop")
    assert stop_response.status_code == 200
    assert stop_response.json()["status"] == "SHUTOFF"

    start_response = client.post(f"/api/v1/vms/{vm_id}/start")
    assert start_response.status_code == 200
    assert start_response.json()["status"] == "ACTIVE"

    reboot_response = client.post(f"/api/v1/vms/{vm_id}/reboot")
    assert reboot_response.status_code == 200
    assert reboot_response.json()["status"] == "REBOOT"


def test_lifecycle_action_on_missing_vm_returns_404():
    for action in ("start", "stop", "reboot"):
        response = client.post(f"/api/v1/vms/missing/{action}")
        assert response.status_code == 404
        assert response.json()["detail"] == "VM not found"


def test_delete_vm():
    vm_id = create_test_vm()

    response = client.delete(f"/api/v1/vms/{vm_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "VM deleted"

    get_response = client.get(f"/api/v1/vms/{vm_id}")
    assert get_response.status_code == 404


def test_delete_missing_vm_returns_404():
    response = client.delete("/api/v1/vms/missing")

    assert response.status_code == 404


def test_create_vm_requires_name():
    response = client.post(
        "/api/v1/vms",
        json={
            "name": "",
            "image_id": "ubuntu",
            "flavor_id": "small",
            "network_id": "net1"
        }
    )

    assert response.status_code == 422
