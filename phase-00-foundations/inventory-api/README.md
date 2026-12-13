# Network Inventory API (Core Domain)



> Part of **Phase 0 – Foundations** in my AI Engineering study roadmap.



## Overview



Core domain layer for a network device inventory system focused on telecom infrastructure. This project applies modern Python and software design fundamentals to a real-world networking context—bridging my background in telecom with my transition into Software and AI Engineering, and laying the groundwork for a future FastAPI service.



## Key Concepts Applied



- **Object-Oriented Programming:** `Device` entity with lifecycle methods (`activate`, `set_maintenance`, `deactivate`).
- **Encapsulation & Validation:** `@property` getters and setters protecting `hostname` and `ip_address` (validated via Python's built-in `ipaddress` module), plus a read-only `status`.
- **Composition:** `Inventory` service managing a collection of `Device` instances with uniqueness checks and defensive copies (`.copy()`).
- **Modern Python Typing & Contracts:** `DeviceStatus` (`StrEnum`), `InventorySummary` (`@dataclass`), and full type hints throughout.
- **Custom Exception Hierarchy:** `InventoryError`, `DuplicateDeviceError`, and `DeviceNotFoundError`.



## Project Structure
```text
inventory-api/
├── main.py
├── README.md
└── src/
    └── inventory/
        ├── exceptions.py
        ├── models.py
        └── service.py
```


## Prerequisites



Python 3.11+ (required for `enum.StrEnum`)


## How to Run



```bash

# From the repository root

cd phase-00-foundations/inventory-api



python3 -m venv .venv

source .venv/bin/activate

python main.py

```



## Next Steps



Add automated unit tests with `pytest` (Week 2).
Expose the domain layer via FastAPI REST endpoints in upcoming phases.