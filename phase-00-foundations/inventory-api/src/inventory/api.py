from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.inventory.exceptions import DeviceNotFoundError, DuplicateDeviceError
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


@app.exception_handler(DeviceNotFoundError)
def device_not_found_handler(_request: Request, exc: DeviceNotFoundError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc)},
    )


@app.exception_handler(DuplicateDeviceError)
def duplicate_device_handler(_request: Request, exc: DuplicateDeviceError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": str(exc)},
    )


@app.exception_handler(ValueError)
def value_error_handler(_request: Request, exc: ValueError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"detail": str(exc)},
    )


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post(
    "/devices",
    response_model=DeviceResponse,
    status_code=status.HTTP_201_CREATED,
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
        return inventory.list_by_status(device_status)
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


@app.delete("/devices/{hostname}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(hostname: str) -> None:
    inventory.remove_device(hostname)
