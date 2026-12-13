from src.inventory.models import Device
from src.inventory.service import Inventory

# Create devices
router_rj = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="Huawei", model="NE40E")
router_sp = Device(hostname="router_sp", ip_address="10.0.0.2", vendor="Cisco", model="ASR903")
switch_core = Device(hostname="switch_core", ip_address="10.0.0.3", vendor="Juniper", model="EX4300")
router_sp.set_maintenance()

# Populate inventory
inventory = Inventory()
inventory.add_device(router_rj)
inventory.add_device(router_sp)
inventory.add_device(switch_core)

# Lookup and filter devices
print(f"Total devices: {len(inventory)}")
for device in inventory.list_all():
    print(f" - {device}")

print(inventory.find_by_hostname("router_rj"))
print(inventory.find_by_hostname("nonexistent"))

print(f"Active: {inventory.list_by_status('active')}")
print(f"Maintenance: {inventory.list_by_status('maintenance')}")

# Test business rule validations
try:
    inventory.add_device(Device(hostname="router_rj", ip_address="10.0.0.5", vendor="Huawei", model="NE40E"))
except ValueError as e:
    print(f"Error adding device: {e}")

try:
    inventory.add_device(Device(hostname="router_es", ip_address="10.0.0.2", vendor="Cisco", model="ASR901"))
except ValueError as e:
    print(f"Error adding device: {e}")

try:
    inventory.remove_device("router_mg")
except ValueError as e:
    print(f"Error removing device: {e}")

try:
    inventory.list_by_status("broken")
except ValueError as e:
    print(f"Error listing devices: {e}")

# Remove device
inventory.remove_device("router_sp")
print(f"Devices after removal: {len(inventory)}")