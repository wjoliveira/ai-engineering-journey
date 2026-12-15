from src.inventory.models import Device, DeviceStatus

def test_create_device_with_default_status() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    assert device.hostname == "router_rj"
    assert device.ip_address == "10.0.0.1"
    assert device.vendor == "XPTO"
    assert device.model == "XPTO-1"
    assert device.status == DeviceStatus.ACTIVE


def test_create_device_strips_whitespace() -> None:
    device = Device(hostname="   router_rj   ", ip_address="  10.0.0.1  ", vendor="XPTO", model="XPTO-1")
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
    expected = "[ACTIVE] router_rj (10.0.0.1) - XPTO XPTO-1"

    assert device.summary() == expected
    assert str(device) == expected
    

def test_device_repr() -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    expected = (
        "Device(hostname='router_rj', ip_address='10.0.0.1', "
        "vendor='XPTO', model='XPTO-1', status=<DeviceStatus.ACTIVE: 'active'>)"
    )

    assert repr(device) == expected
