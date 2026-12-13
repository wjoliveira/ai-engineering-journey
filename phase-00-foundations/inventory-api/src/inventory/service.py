from src.inventory.models import Device


class Inventory:
    def __init__(self) -> None:
        self._devices: list[Device] = []

    def add_device(self, device: Device) -> None:
        for existing in self._devices:
            if existing.hostname == device.hostname:
                raise ValueError(f"Device with hostname '{device.hostname}' already exists.")
            if existing.ip_address == device.ip_address:
                raise ValueError(f"Device with IP '{device.ip_address}' already exists.")
        self._devices.append(device)

    def find_by_hostname(self, hostname: str) -> Device | None:
        for device in self._devices:
            if device.hostname == hostname:
                return device
        return None

    def remove_device(self, hostname: str) -> None:
        device = self.find_by_hostname(hostname)
        if device is None:
            raise ValueError(f"Device '{hostname}' not found")
        self._devices.remove(device)

    def list_all(self) -> list[Device]:
        return self._devices.copy()

    def list_by_status(self, status: str) -> list[Device]:
        if status not in Device.VALID_STATUSES:
            raise ValueError(f"Invalid status: {status!r}")
        return [device for device in self._devices if device.status == status]

    def __len__(self) -> int:
        return len(self._devices)