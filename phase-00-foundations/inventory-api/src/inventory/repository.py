from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.inventory.db_models import DeviceRecord
from src.inventory.exceptions import DeviceNotFoundError, DuplicateDeviceError
from src.inventory.models import Device, DeviceStatus, InventorySummary


class PostgresInventoryRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def _to_domain(self, record: DeviceRecord) -> Device:
        return Device(
            hostname=record.hostname,
            ip_address=record.ip_address,
            vendor=record.vendor,
            model=record.model,
            status=DeviceStatus(record.status),
        )

    def add_device(self, device: Device) -> Device:
        record = DeviceRecord(
            hostname=device.hostname,
            ip_address=device.ip_address,
            vendor=device.vendor,
            model=device.model,
            status=device.status.value,
        )
        self._session.add(record)
        try:
            self._session.commit()
        except IntegrityError as exc:
            self._session.rollback()
            raise DuplicateDeviceError(
                f"Device with hostname '{device.hostname}' or \
                IP '{device.ip_address}' already exists"
            ) from exc
        return device

    def find_by_hostname(self, hostname: str) -> Device | None:
        record = self._session.get(DeviceRecord, hostname)
        if record is None:
            return None
        return self._to_domain(record)

    def list_all(self) -> list[Device]:
        records = self._session.scalars(select(DeviceRecord)).all()
        return [self._to_domain(record) for record in records]

    def list_by_status(self, status: DeviceStatus) -> list[Device]:
        stmt = select(DeviceRecord).where(DeviceRecord.status == status.value)
        records = self._session.scalars(stmt).all()
        return [self._to_domain(record) for record in records]

    def update_status(self, hostname: str, new_status: DeviceStatus) -> Device:
        record = self._session.get(DeviceRecord, hostname)
        if record is None:
            raise DeviceNotFoundError(f"Device '{hostname}' not found")

        device = self._to_domain(record)
        if new_status == DeviceStatus.ACTIVE:
            device.activate()
        elif new_status == DeviceStatus.MAINTENANCE:
            device.set_maintenance()
        elif new_status == DeviceStatus.INACTIVE:
            device.deactivate()

        record.status = device.status.value
        self._session.commit()
        return device

    def remove_device(self, hostname: str) -> None:
        record = self._session.get(DeviceRecord, hostname)
        if record is None:
            raise DeviceNotFoundError(f"Device '{hostname}' not found")
        self._session.delete(record)
        self._session.commit()

    def get_summary(self) -> InventorySummary:
        devices = self.list_all()
        return InventorySummary(
            total=len(devices),
            active=len([1 for d in devices if d.status == DeviceStatus.ACTIVE]),
            maintenance=len([1 for d in devices if d.status == DeviceStatus.MAINTENANCE]),
            inactive=len([1 for d in devices if d.status == DeviceStatus.INACTIVE]),
        )
