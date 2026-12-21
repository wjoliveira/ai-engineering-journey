class InventoryError(Exception):
    """Base exception for support domain errors."""


class DuplicateDeviceError(InventoryError):
    """Raise when attempted to register a device that already exists."""


class DeviceNotFoundError(InventoryError):
    """Raise when a device is not found."""
