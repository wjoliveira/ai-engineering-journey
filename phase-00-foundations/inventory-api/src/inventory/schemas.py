from pydantic import BaseModel, ConfigDict

from src.inventory.models import DeviceStatus


class DeviceCreate(BaseModel):
    hostname: str
    ip_address: str
    vendor: str
    model: str
    status: DeviceStatus = DeviceStatus.ACTIVE


class DeviceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    hostname: str
    ip_address: str
    vendor: str
    model: str
    status: DeviceStatus


class InventorySummaryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    total: int
    active: int
    maintenance: int
    inactive: int


class DeviceStatusUpdate(BaseModel):
    status: DeviceStatus
