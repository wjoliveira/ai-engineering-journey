from src.inventory.exceptions import DeviceNotFoundError, DuplicateDeviceError
from src.inventory.models import Device, DeviceStatus, InventorySummary


class Inventory:
    def __init__(self) -> None:
        self._devices: list[Device] = []

    def add_device(self, device: Device) -> None:
        for existing in self._devices:
            if existing.hostname == device.hostname:
                raise DuplicateDeviceError(
                    f"Device with hostname '{device.hostname}' already exists."
                )
            if existing.ip_address == device.ip_address:
                raise DuplicateDeviceError(f"Device with IP '{device.ip_address}' already exists.")
        self._devices.append(device)

    def find_by_hostname(self, hostname: str) -> Device | None:
        for device in self._devices:
            if device.hostname == hostname:
                return device
        return None

    def remove_device(self, hostname: str) -> None:
        device = self.find_by_hostname(hostname)
        if device is None:
            raise DeviceNotFoundError(f"Device '{hostname}' not found")
        self._devices.remove(device)

    def list_all(self) -> list[Device]:
        return self._devices.copy()

    def list_by_status(self, status: DeviceStatus) -> list[Device]:
        if not isinstance(status, DeviceStatus):
            raise ValueError(f"Invalid status: {status!r}. Expected a DeviceStatus member.")
        return [device for device in self._devices if device.status == status]

    def __len__(self) -> int:
        return len(self._devices)

    def get_summary(self) -> InventorySummary:
        return InventorySummary(
            total=len(self),
            active=len(self.list_by_status(DeviceStatus.ACTIVE)),
            maintenance=len(self.list_by_status(DeviceStatus.MAINTENANCE)),
            inactive=len(self.list_by_status(DeviceStatus.INACTIVE)),
        )
