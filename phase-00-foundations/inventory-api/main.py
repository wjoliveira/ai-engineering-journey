from src.inventory.models import Device

router_rj = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="Huawei", model="NE40E")
router_sp = Device(hostname="router_sp", ip_address="10.0.0.2", vendor="Cisco", model="ASR903")
"""
print(f"Initial state:{router_rj}")
print(f"Initial state:{router_sp}")

router_rj.set_maintenance()
print(f"After maintenance:{router_rj}")
print(f"After maintenance:{router_sp}")

router_sp.deactivate()
print(f"After deactivation:{router_rj}")
print(f"After deactivation:{router_sp}")

router_rj.activate()
router_sp.activate()
print(f"After reactivation:{router_rj}")
print(f"After reactivation:{router_sp}")

print(repr(router_rj))
print(repr(router_sp))
"""
print("--- Testing validations ---")

# 1. Hostname empty
try:
    Device(hostname="   ", ip_address="10.0.0.3", vendor="Cisco", model="ASR901")
except ValueError as e:
    print(f"Blocked empty hostname: {e}")

# 2. IP Address not valid
try:
    Device(hostname="router_es", ip_address="10.0.0.999", vendor="Cisco", model="ASR901")
except ValueError as e:
    print(f"Blocked not valid ip address: {e}")

# 3. Change status direct
try:
    router_rj.status = "broken"
except AttributeError as e:
    print(f"Blocked direct status change: {e}")

# 4. Set Maintenance in a device inactive
router_sp.deactivate()
try:
    router_sp.set_maintenance()
except ValueError as e:
    print(f"Blocked set maintenance for inactive device: {e}")
