import ipaddress
from dataclasses import dataclass
from enum import StrEnum


class DeviceStatus(StrEnum):
    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    INACTIVE = "inactive"


@dataclass
class InventorySummary:
    total: int
    active: int
    maintenance: int
    inactive: int


class Device:
    def __init__(
        self,
        hostname: str,
        ip_address: str,
        vendor: str,
        model: str,
        status: DeviceStatus = DeviceStatus.ACTIVE,
    ) -> None:
        self.hostname = hostname
        self.ip_address = ip_address
        self.vendor = vendor
        self.model = model
        if not isinstance(status, DeviceStatus):
            raise ValueError(f"Invalid status: {status!r}. Expected a DeviceStatus member.")
        self._status = status

    @property
    def status(self) -> DeviceStatus:
        return self._status

    @property
    def hostname(self) -> str:
        return self._hostname

    @hostname.setter
    def hostname(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Hostname cannot be empty.")
        self._hostname = cleaned

    @property
    def ip_address(self) -> str:
        return self._ip_address

    @ip_address.setter
    def ip_address(self, value: str) -> None:
        cleaned = value.strip()
        try:
            ipaddress.ip_address(cleaned)
        except ValueError:
            raise ValueError(f"Invalid IP address: {value!r}")
        self._ip_address = cleaned

    def activate(self) -> None:
        self._status = DeviceStatus.ACTIVE

    def set_maintenance(self) -> None:
        if self._status == DeviceStatus.INACTIVE:
            raise ValueError("Cannot set an inactive device to maintenance. Activate it first.")
        self._status = DeviceStatus.MAINTENANCE

    def deactivate(self) -> None:
        self._status = DeviceStatus.INACTIVE

    def summary(self) -> str:
        return (
            f"[{self.status.upper()}] {self.hostname}"
            f"({self.ip_address}) - {self.vendor} {self.model}"
        )

    def __str__(self) -> str:
        return self.summary()

    def __repr__(self) -> str:
        return (
            f"Device(hostname={self.hostname!r}, ip_address={self.ip_address!r}, "
            f"vendor={self.vendor!r}, model={self.model!r}, status={self.status!r})"
        )
