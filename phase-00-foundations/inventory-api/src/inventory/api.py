from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from src.inventory.database import Base, engine, get_db
from src.inventory.exceptions import DeviceNotFoundError, DuplicateDeviceError
from src.inventory.models import Device, DeviceStatus
from src.inventory.repository import PostgresInventoryRepository
from src.inventory.schemas import (
    DeviceCreate,
    DeviceResponse,
    DeviceStatusUpdate,
    InventorySummaryResponse,
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Network Inventory API", lifespan=lifespan)


def get_repository(db: Session = Depends(get_db)) -> PostgresInventoryRepository:
    return PostgresInventoryRepository(db)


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
def create_device(
    payload: DeviceCreate,
    repo: PostgresInventoryRepository = Depends(get_repository),
) -> Device:
    device = Device(
        hostname=payload.hostname,
        ip_address=payload.ip_address,
        vendor=payload.vendor,
        model=payload.model,
        status=payload.status,
    )
    return repo.add_device(device)


@app.get("/devices", response_model=list[DeviceResponse])
def list_devices(
    device_status: DeviceStatus | None = None,
    repo: PostgresInventoryRepository = Depends(get_repository),
) -> list[Device]:
    if device_status is not None:
        return repo.list_by_status(device_status)
    return repo.list_all()


@app.get("/devices/summary", response_model=InventorySummaryResponse)
def get_summary(
    repo: PostgresInventoryRepository = Depends(get_repository),
) -> InventorySummaryResponse:
    return repo.get_summary()


@app.get("/devices/{hostname}", response_model=DeviceResponse)
def get_device(
    hostname: str, repo: PostgresInventoryRepository = Depends(get_repository)
) -> Device:
    device = repo.find_by_hostname(hostname)
    if device is None:
        raise DeviceNotFoundError(f"Device '{hostname}' not found")
    return device


@app.patch("/devices/{hostname}/status", response_model=DeviceResponse)
def update_device_status(
    hostname: str,
    payload: DeviceStatusUpdate,
    repo: PostgresInventoryRepository = Depends(get_repository),
) -> Device:
    return repo.update_status(hostname, payload.status)


@app.delete("/devices/{hostname}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(
    hostname: str,
    repo: PostgresInventoryRepository = Depends(get_repository),
) -> None:
    repo.remove_device(hostname)
