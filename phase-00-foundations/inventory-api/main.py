from src.inventory.models import Device

router_rj = Device(hostname="router_rj", ip_address="10.0.0.1", vendor="Huawei", model="NE40E")
router_sp = Device(hostname="router_sp", ip_address="10.0.0.2", vendor="Cisco", model="ASR903")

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
