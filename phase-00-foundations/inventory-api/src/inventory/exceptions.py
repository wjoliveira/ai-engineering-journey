class SupportError(Exception):
    """Base exception for support domain errors."""


class DuplicateDeviceError(SupportError):
    """Raise when attempted to register a device that already exists."""


class DeviceNotFoundError(SupportError):
    """Raise when a device is not found."""