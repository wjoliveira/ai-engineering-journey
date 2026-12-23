import pytest

from src.inventory.models import Device, DeviceStatus


def test_create_device_with_default_status() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    assert device.hostname == "router_rj"
    assert device.ip_address == "10.0.0.1"
    assert device.vendor == "XPTO"
    assert device.model == "XPTO-1"
    assert device.status == DeviceStatus.ACTIVE


def test_create_device_strips_whitespace() -> None:
    device = Device(
        hostname="   router_rj   ", ip_address="  10.0.0.1  ", vendor="XPTO", model="XPTO-1"
    )
    assert device.hostname == "router_rj"
    assert device.ip_address == "10.0.0.1"
    assert device.vendor == "XPTO"
    assert device.model == "XPTO-1"
    assert device.status == DeviceStatus.ACTIVE


def test_device_lifecycle_transitions() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    device.set_maintenance()
    assert device.status == DeviceStatus.MAINTENANCE
    device.deactivate()
    assert device.status == DeviceStatus.INACTIVE
    device.activate()
    assert device.status == DeviceStatus.ACTIVE


def test_device_summary_and_str() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    expected = "[ACTIVE] router_rj(10.0.0.1) - XPTO XPTO-1"

    assert device.summary() == expected
    assert str(device) == expected


def test_device_repr() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    expected = (
        "Device(hostname='router_rj', ip_address='10.0.0.1', "
        "vendor='XPTO', model='XPTO-1', status=<DeviceStatus.ACTIVE: 'active'>)"
    )

    assert repr(device) == expected


@pytest.mark.parametrize("invalid_hostname", ["", "   ", "\t\n"])
def test_create_device_invalid_hostname(invalid_hostname: str) -> None:
    with pytest.raises(ValueError, match="Hostname cannot be empty"):
        Device(hostname=invalid_hostname, ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")


@pytest.mark.parametrize("invalid_ip_address", ["999.999.999.999", "not-an-ip", "", "10.0.0"])
def test_create_device_invalid_ip(invalid_ip_address: str) -> None:
    with pytest.raises(ValueError, match="Invalid IP address"):
        Device(hostname="router_rj", ip_address=invalid_ip_address, vendor="XPTO", model="XPTO-1")


@pytest.mark.parametrize("invalid_status", ["broken", "active", ""])
def test_create_device_invalid_status(invalid_status: str) -> None:
    with pytest.raises(ValueError, match="Invalid status"):
        Device(
            hostname="router_rj",
            ip_address="10.0.0.1",
            vendor="XPTO",
            model="XPTO-1",
            status=invalid_status,
        )


def test_cannot_set_inactive_device_to_maintenance() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    device.deactivate()
    with pytest.raises(ValueError, match="Cannot set an inactive device to maintenance"):
        device.set_maintenance()


def test_status_is_read_only() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    with pytest.raises(AttributeError):
        device.status = DeviceStatus.INACTIVE


def test_create_device_with_ipv6() -> None:
    device = Device(hostname="router_rj", ip_address="2001:db8::1", vendor="XPTO", model="XPTO-1")
    assert device.hostname == "router_rj"
    assert device.ip_address == "2001:db8::1"
    assert device.vendor == "XPTO"
    assert device.model == "XPTO-1"
    assert device.status == DeviceStatus.ACTIVE


def test_update_hostname_and_ip_after_creation() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    device.hostname = "   core_sp     "
    device.ip_address = " 10.0.0.99 "

    assert device.hostname == "core_sp"
    assert device.ip_address == "10.0.0.99"

    with pytest.raises(ValueError, match="Hostname cannot be empty"):
        device.hostname = "   "

    with pytest.raises(ValueError, match="invalid-ip"):
        device.ip_address = "invalid-ip"
