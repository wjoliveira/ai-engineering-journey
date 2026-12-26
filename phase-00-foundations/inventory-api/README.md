# Network Inventory API

> Part of **Phase 0 – Foundations** in my AI Engineering study roadmap.

## Overview

A RESTful network device inventory API focused on telecom infrastructure, built with **FastAPI**, **Pydantic**, and a decoupled core domain layer in pure Python. This project applies modern Python and clean architecture fundamentals to a real-world networking context—bridging my background in telecom with my transition into Software and AI Engineering.

## Key Concepts Applied

- **Object-Oriented Programming:** `Device` entity with lifecycle methods (`activate`, `set_maintenance`, `deactivate`).
- **Encapsulation & Validation:** `@property` getters and setters protecting `hostname` and `ip_address` (validated via Python's built-in `ipaddress` module), plus a read-only `status`.
- **Composition:** `Inventory` service managing a collection of `Device` instances with uniqueness checks and defensive copies (`.copy()`).
- **Modern Python Typing & Contracts:** `DeviceStatus` (`StrEnum`), `InventorySummary` (`@dataclass`), Pydantic schemas (`BaseModel` with `from_attributes=True`), and full type hints throughout.
- **Custom Exception Hierarchy & Global HTTP Mapping:** `InventoryError`, `DuplicateDeviceError`, and `DeviceNotFoundError` translated into HTTP `404`, `409`, and `422` responses via FastAPI global exception handlers.
- **Automated Testing & Code Quality:** 40 automated tests (31 unit tests + 9 API integration tests with `TestClient`), 100% test coverage (`pytest-cov`), and linting/formatting enforced with `ruff`.

## Project Structure

```text
inventory-api/
├── main.py
├── pyproject.toml
├── README.md
├── src/
│   └── inventory/
│       ├── __init__.py
│       ├── api.py
│       ├── exceptions.py
│       ├── models.py
│       ├── schemas.py
│       └── service.py
└── tests/
    ├── test_api.py
    ├── test_models.py
    └── test_service.py
```

## Prerequisites



Python 3.11+ (required for `enum.StrEnum`)



## How to Run



```bash

# From the repository root
cd phase-00-foundations/inventory-api

python3 -m venv .venv
source .venv/bin/activate

# Install runtime and development dependencies
pip install fastapi "uvicorn[standard]" httpx2 pytest pytest-cov ruff

# Start the API server
uvicorn src.inventory.api:app --reload

```

### Once running, access the interactive Swagger UI documentation at:

- http://127.0.0.1:8000/docs


## API Endpoints

| Method | Endpoint | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | Health check | `200` |
| `POST` | `/devices` | Register a new network device | `201`, `409`, `422` |
| `GET` | `/devices` | List devices (optional `?device_status=`) | `200` |
| `GET` | `/devices/summary` | Inventory count by status | `200` |
| `GET` | `/devices/{hostname}` | Get a single device by hostname | `200`, `404` |
| `PATCH` | `/devices/{hostname}/status` | Update device lifecycle status | `200`, `404`, `422` |
| `DELETE` | `/devices/{hostname}` | Remove a device from inventory | `204`, `404` |

### Example Usage (curl)

```bash
# Create a device
curl -X POST [http://127.0.0.1:8000/devices](http://127.0.0.1:8000/devices) \
  -H "Content-Type: application/json" \
  -d '{"hostname":"router_rj","ip_address":"10.0.0.1","vendor":"Cisco","model":"ISR4331","status":"active"}'

# List active devices
curl "[http://127.0.0.1:8000/devices?device_status=active](http://127.0.0.1:8000/devices?device_status=active)"

# Update device status
curl -X PATCH [http://127.0.0.1:8000/devices/router_rj/status](http://127.0.0.1:8000/devices/router_rj/status) \
  -H "Content-Type: application/json" \
  -d '{"status":"maintenance"}'

# Get inventory summary
curl [http://127.0.0.1:8000/devices/summary](http://127.0.0.1:8000/devices/summary)
```


## Testing & Code Quality


Run the test suite with coverage:

```bash
pytest -v --cov=src --cov-report=term-missing

```

Run linting and formatting checks:

```bash
ruff check .
ruff format --check .
```


## Next Steps

- [x] Implement core domain entities, validations, and custom exceptions
- [x] Add automated unit tests with `pytest` (100% coverage) and code quality checks with `ruff`
- [x] Expose the domain as a REST API using **FastAPI** and **Pydantic** schemas
- [ ] Add a persistence layer (PostgreSQL) and async database operations
- [ ] Containerize the application with **Docker**