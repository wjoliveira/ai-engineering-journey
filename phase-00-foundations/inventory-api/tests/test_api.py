from collections.abc import Generator

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from src.inventory.api import app
from src.inventory.database import Base, get_db


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db() -> Generator[Session, None, None]:
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


def test_health_check(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "ok"}


def test_create_device(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }

    device_response = client.post("/devices", json=payload)
    assert device_response.status_code == status.HTTP_201_CREATED
    assert device_response.json() == payload


def test_create_duplicate_device_returns_409(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }

    client.post("/devices", json=payload)
    duplicate_response = client.post("/devices", json=payload)
    assert duplicate_response.status_code == status.HTTP_409_CONFLICT
    assert "detail" in duplicate_response.json()


def test_create_device_with_invalid_ip_address_returns_422(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "not-an-ip",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }

    response = client.post("/devices", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
    assert "detail" in response.json()


def test_list_devices_filtered_by_status(client: TestClient) -> None:
    payload1 = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }
    client.post("/devices", json=payload1)

    payload2 = {
        "hostname": "device2",
        "ip_address": "10.0.0.2",
        "vendor": "vendor1",
        "model": "model1",
        "status": "inactive",
    }
    client.post("/devices", json=payload2)

    full_response = client.get("/devices")
    assert full_response.status_code == status.HTTP_200_OK
    assert len(full_response.json()) == 2

    status_response = client.get("/devices", params={"device_status": "active"})
    assert status_response.status_code == status.HTTP_200_OK
    assert len(status_response.json()) == 1
    assert status_response.json()[0]["hostname"] == "device1"


def test_get_summary(client: TestClient) -> None:
    payload1 = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }
    client.post("/devices", json=payload1)

    payload2 = {
        "hostname": "device2",
        "ip_address": "10.0.0.2",
        "vendor": "vendor1",
        "model": "model1",
        "status": "inactive",
    }
    client.post("/devices", json=payload2)

    response = client.get("/devices/summary")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"total": 2, "active": 1, "maintenance": 0, "inactive": 1}


def test_get_device(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }
    client.post("/devices", json=payload)

    get_response = client.get("/devices/device1")
    assert get_response.status_code == status.HTTP_200_OK
    assert get_response.json() == payload

    non_existing_response = client.get("/devices/nonexisting")
    assert non_existing_response.status_code == status.HTTP_404_NOT_FOUND
    assert "detail" in non_existing_response.json()


def test_update_status(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }
    client.post("/devices", json=payload)

    response = client.patch("/devices/device1/status", json={"status": "active"})
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "active"

    update_payload = {"status": "maintenance"}
    response = client.patch("/devices/device1/status", json=update_payload)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "maintenance"

    update_payload = {"status": "inactive"}
    response = client.patch("/devices/device1/status", json=update_payload)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "inactive"

    update_payload = {"status": "maintenance"}
    response = client.patch("/devices/device1/status", json=update_payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
    assert "detail" in response.json()

    update_payload = {"status": "active"}
    response = client.patch("/devices/device1/status", json=update_payload)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "active"

    update_payload = {"status": "inactive"}
    response = client.patch("/devices/device2/status", json=update_payload)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert "detail" in response.json()


def test_remove_device(client: TestClient) -> None:
    payload = {
        "hostname": "device1",
        "ip_address": "10.0.0.1",
        "vendor": "vendor1",
        "model": "model1",
        "status": "active",
    }
    client.post("/devices", json=payload)

    response = client.delete("/devices/device1")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    non_existing_response = client.get("/devices/device1")
    assert non_existing_response.status_code == status.HTTP_404_NOT_FOUND
    assert "detail" in non_existing_response.json()

    delete_non_existing = client.delete("/devices/device1")
    assert delete_non_existing.status_code == status.HTTP_404_NOT_FOUND
    assert "detail" in delete_non_existing.json()
