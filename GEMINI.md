# Project Overview: xstock Plugin

The `xstock` project is a comprehensive inventory management plugin designed for the `xcore` framework. It provides a modular, asynchronous system for tracking products, categories, suppliers, orders, and complex logistical operations across multiple locations.

## Core Purpose
Automate and optimize stock management through:
- **Multi-location Inventory:** Tracking stock levels and safety stock across warehouses and stores.
- **Logistics & TMS:** Managing site-to-site transfers with shipment tracking.
- **Advanced Analytics:** Implementing ABC analysis for inventory valuation and Simple Exponential Smoothing for demand forecasting.
- **Automated Tasks:** Scheduled checks for low stock and periodic demand forecast updates.

## Technology Stack
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) integrated with the `xcore` plugin system.
- **ORM:** [SQLAlchemy 2.0](https://www.sqlalchemy.org/) with `Mapped` and `mapped_column` for strong typing.
- **Asynchronous IO:** [aiosqlite](https://aiosqlite.omnilib.dev/) for asynchronous database interactions.
- **Validation:** [Pydantic v2](https://docs.pydantic.dev/) for data modeling and request/response validation.
- **Architecture:** Modular Layered Architecture (Models -> Repositories -> Services -> Routers).

## Project Structure
- `src/models/`: SQLAlchemy database models using modern Mapped types.
- `src/repositories/`: Data access layer with asynchronous CRUD operations.
- `src/services/`: Business logic, including forecasting algorithms and logistics orchestration.
- `src/routers/`: FastAPI routes organized by entity, using Pydantic schemas for I/O.
- `src/schemas/`: Pydantic models for request validation and response formatting.
- `src/tasks.py`: Background tasks (scheduled via `xcore`'s scheduler).
- `plugin.yaml`: Manifest for the `xcore` plugin system.

---

## Building and Running

### Prerequisites
- Python 3.10+
- `xcore` framework installed in the environment.
- Dependencies: `fastapi`, `sqlalchemy`, `aiosqlite`, `pydantic`.

### Running as a Plugin
1. Ensure the `xstock` directory is in the `plugins/` folder of your `xcore` application.
2. The `xcore` kernel will automatically detect the plugin via `plugin.yaml`.
3. The entry point is defined as `src/main.py:get_plugin`.

### Development Environment
- Database: Defaults to a local SQLite file (`stock.db`).
- Testing: TODO: Implement a test suite using `pytest-asyncio`.

---

## Development Conventions

### 1. Asynchronous First
All database interactions, services, and route handlers must be `async`. Use `await` for all repository and service calls.

### 2. Typing & Mappings
- Use SQLAlchemy 2.0 `Mapped[Type]` for all model columns.
- Ensure Pydantic schemas are used for all endpoint inputs and outputs (via `response_model`).
- Prefer `Decimal` for currency and precise numerical values.

### 3. Layered Responsibility
- **Models:** Define the database schema and simple properties (e.g., `total_quantity`).
- **Repositories:** Handle raw SQL/ORM logic (e.g., `get_by_reference`).
- **Services:** Implement complex business rules and coordinate between repositories (e.g., `LogisticsService.create_transfer`).
- **Routers:** Manage HTTP-specific logic, status codes, and Pydantic validation.

### 4. Naming & Style
- Use English for all code symbols, filenames, and documentation.
- Follow PEP 8 guidelines.
- Route prefixes should follow the `/xstock/<entity>` pattern.
