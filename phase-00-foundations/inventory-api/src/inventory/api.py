from fastapi import FastAPI

from src.inventory.exceptions import DeviceNotFoundError
from src.inventory.models import Device, DeviceStatus
from src.inventory.schemas import (
    DeviceCreate,
    DeviceResponse,
    DeviceStatusUpdate,
    InventorySummaryResponse,
)
from src.inventory.service import Inventory

app = FastAPI(title="Network Inventory API", version="0.1.0")
inventory = Inventory()


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post(
    "/devices",
    response_model=DeviceResponse,
    status_code=201,
)
def create_device(payload: DeviceCreate) -> Device:
    device = Device(
        hostname=payload.hostname,
        ip_address=payload.ip_address,
        vendor=payload.vendor,
        model=payload.model,
        status=payload.status,
    )
    inventory.add_device(device)
    return device


@app.get("/devices", response_model=list[DeviceResponse])
def list_devices(device_status: DeviceStatus | None = None) -> list[Device]:
    if device_status is not None:
        return inventory.list_devices_by_status(device_status)
    return inventory.list_all()


@app.get("/devices/summary", response_model=InventorySummaryResponse)
def get_summary() -> InventorySummaryResponse:
    return inventory.get_summary()


@app.get("/devices/{hostname}", response_model=DeviceResponse)
def get_device(hostname: str) -> Device:
    device = inventory.find_by_hostname(hostname)
    if device is None:
        raise DeviceNotFoundError(f"Device '{hostname}' not found")
    return device


@app.patch("/devices/{hostname}/status", response_model=DeviceResponse)
def update_device_status(hostname: str, payload: DeviceStatusUpdate) -> Device:
    device = inventory.find_by_hostname(hostname)
    if device is None:
        raise DeviceNotFoundError(f"Device '{hostname}' not found")

    if payload.status == DeviceStatus.ACTIVE:
        device.activate()
    elif payload.status == DeviceStatus.MAINTENANCE:
        device.set_maintenance()
    elif payload.status == DeviceStatus.INACTIVE:
        device.deactivate()

    return device


@app.delete("/devices/{hostname}", status_code=204)
def delete_device(hostname: str) -> None:
    inventory.remove_device(hostname)
