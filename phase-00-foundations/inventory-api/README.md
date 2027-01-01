# Network Inventory API
![CI - Inventory API](https://github.com/wjoliveira/ai-engineering-journey/actions/workflows/ci.yml/badge.svg)

A RESTful API for managing network devices, built with **FastAPI**, **SQLAlchemy 2.0**, and **PostgreSQL**, following Clean Architecture and Repository Pattern principles.

## Architecture & Tech Stack

- **Python 3.11+** (`StrEnum`, modern type hints)
- **FastAPI** + **Pydantic** (HTTP layer, schemas, dependency injection)
- **SQLAlchemy 2.0** + **PostgreSQL 16** (persistence layer via Repository Pattern)
- **Docker** & **Docker Compose** (containerized API + database with isolated bridge network, healthcheck, and persistent volume)
- **Pytest** + **SQLite in-memory** (fast, isolated API integration tests using `app.dependency_overrides`)
- **Ruff** (linting and formatting)

### Project Structure

```text
inventory-api/
├── src/inventory/
│   ├── api.py          # FastAPI routes, lifespan, exception handlers, Depends
│   ├── database.py     # SQLAlchemy engine, SessionLocal, get_db
│   ├── db_models.py    # ORM table mapping (devices)
│   ├── exceptions.py   # Domain exceptions
│   ├── models.py       # Pure Python domain entity (Device, DeviceStatus)
│   ├── repository.py   # PostgresInventoryRepository
│   ├── schemas.py      # Pydantic request/response contracts
│   └── service.py      # In-memory Inventory reference service
├── tests/
│   ├── test_api.py
│   ├── test_models.py
│   └── test_service.py
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── requirements.txt
```

## Prerequisites

- **Docker** and **Docker Compose** (to run the full stack)
- **Python 3.11+** (optional, for local development and running tests)

## Running with Docker Compose (Recommended)

1. Navigate to the project directory:
   ```bash
   cd phase-00-foundations/inventory-api
   ```

2. Create your local `.env` file from the example:
   ```bash
   cp .env.example .env
   ```

3. Build and start the API and PostgreSQL containers:
   ```bash
   docker compose up --build -d
   ```

4. Verify both services are running and healthy:
   ```bash
   docker compose ps
   curl http://127.0.0.1:8000/health
   ```

5. Access the interactive API documentation (Swagger UI):
   - `http://127.0.0.1:8000/docs`

6. Stop the stack (preserves the `postgres_data` volume):
   ```bash
   docker compose down
   ```

## Local Development & Testing

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install httpx pytest pytest-cov ruff
   ```

2. Run linting, formatting checks, and the full test suite with coverage:
   ```bash
   ruff check . && ruff format --check .
   pytest --cov=src --cov-report=term-missing -v
   ```

> **Note:** API tests run against an isolated in-memory SQLite database via FastAPI's `dependency_overrides`, so they execute without requiring a running PostgreSQL container.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check |
| `POST` | `/devices` | Register a new network device |
| `GET` | `/devices` | List all devices (optional `?device_status=active\|maintenance\|inactive`) |
| `GET` | `/devices/summary` | Get device counts by status |
| `GET` | `/devices/{hostname}` | Retrieve a device by hostname |
| `PATCH` | `/devices/{hostname}/status` | Update device lifecycle status |
| `DELETE` | `/devices/{hostname}` | Remove a device from inventory |