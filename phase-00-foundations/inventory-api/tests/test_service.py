import pytest

from src.inventory.exceptions import DeviceNotFoundError, DuplicateDeviceError
from src.inventory.models import Device, DeviceStatus, InventorySummary
from src.inventory.service import Inventory


@pytest.fixture
def empty_inventory() -> Inventory:
    return Inventory()


@pytest.fixture
def populated_inventory() -> Inventory:
    inventory = Inventory()
    dev1 = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    dev2 = Device(
        hostname="switch_rj",
        ip_address="10.0.0.2",
        vendor="XPTO",
        model="XPTO-2",
        status=DeviceStatus.MAINTENANCE,
    )
    dev3 = Device(
        hostname="firewall_rj",
        ip_address="10.0.0.3",
        vendor="XPTO",
        model="XPTO-3",
        status=DeviceStatus.INACTIVE,
    )
    inventory.add_device(dev1)
    inventory.add_device(dev2)
    inventory.add_device(dev3)
    return inventory


def test_add_device_and_len(empty_inventory: Inventory) -> None:
    device = Device(hostname="test_device", ip_address="10.0.0.4", vendor="XPTO", model="XPTO-4")
    empty_inventory.add_device(device)
    assert len(empty_inventory) == 1


def test_add_duplicate_hostname_raises(populated_inventory: Inventory) -> None:
    device = Device(hostname="router_rj", ip_address="10.0.0.4", vendor="XPTO", model="XPTO-4")
    with pytest.raises(DuplicateDeviceError, match="hostname"):
        populated_inventory.add_device(device)


def test_add_duplicate_ip_raises(populated_inventory: Inventory) -> None:
    device = Device(hostname="test_device", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-4")
    with pytest.raises(DuplicateDeviceError, match="IP"):
        populated_inventory.add_device(device)


def test_find_by_hostname(populated_inventory: Inventory) -> None:
    device = populated_inventory.find_by_hostname("router_rj")
    assert device is not None
    assert device.ip_address == "10.0.0.1"
    assert populated_inventory.find_by_hostname("nonexistent") is None


def test_remove_device_success(populated_inventory: Inventory) -> None:
    populated_inventory.remove_device("router_rj")
    assert len(populated_inventory) == 2
    assert populated_inventory.find_by_hostname("router_rj") is None


def test_remove_nonexistent_device_raises(populated_inventory: Inventory) -> None:
    with pytest.raises(DeviceNotFoundError):
        populated_inventory.remove_device("router_mg")


def test_list_all_returns_defensive_copy(populated_inventory: Inventory) -> None:
    devices = populated_inventory.list_all()
    devices.clear()
    assert len(populated_inventory) == 3


def test_list_by_status_and_invalid_status(populated_inventory: Inventory) -> None:
    active_devices = populated_inventory.list_by_status(DeviceStatus.ACTIVE)
    assert len(active_devices) == 1
    assert active_devices[0].hostname == "router_rj"

    with pytest.raises(ValueError, match="Invalid status"):
        populated_inventory.list_by_status("broken")


def test_get_summary(populated_inventory: Inventory) -> None:
    summary = populated_inventory.get_summary()
    assert summary == InventorySummary(total=3, active=1, maintenance=1, inactive=1)


def test_empty_inventory_summary_and_listing(empty_inventory: Inventory) -> None:
    assert len(empty_inventory) == 0
    assert empty_inventory.list_all() == []
    summary = empty_inventory.get_summary()
    assert summary == InventorySummary(total=0, active=0, maintenance=0, inactive=0)


def test_re_add_removed_device(populated_inventory: Inventory) -> None:
    populated_inventory.remove_device("router_rj")
    assert len(populated_inventory) == 2

    device = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="XPTO", model="XPTO-1")
    populated_inventory.add_device(device)
    assert len(populated_inventory) == 3
    assert populated_inventory.find_by_hostname("router_rj") is not None


def test_list_by_status_returns_empty_when_no_devices_match(populated_inventory: Inventory) -> None:
    populated_inventory.remove_device("firewall_rj")
    assert populated_inventory.list_by_status(DeviceStatus.INACTIVE) == []
