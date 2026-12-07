# IT Asset Management API

A REST API to manage employees, company assets (laptops, monitors, etc.) and asset assignments.

Built with FastAPI, SQLAlchemy, PostgreSQL and Alembic.

## Setup

```bash
# Start PostgreSQL
docker compose up -d

# Install dependencies
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure and migrate the database
cp .env.example .env
alembic upgrade head

# Run the API
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/api/v1/employees` | Create employee |
| GET | `/api/v1/employees` | List employees |
| GET | `/api/v1/employees/{id}` | Get employee |
| PUT | `/api/v1/employees/{id}` | Update employee |
| PATCH | `/api/v1/employees/{id}/deactivate` | Deactivate employee |
| POST | `/api/v1/assets` | Create asset |
| GET | `/api/v1/assets` | List assets |
| GET | `/api/v1/assets/{id}` | Get asset |
| PUT | `/api/v1/assets/{id}` | Update asset |
| PATCH | `/api/v1/assets/{id}/status` | Change asset status |
| DELETE | `/api/v1/assets/{id}` | Delete asset |
| POST | `/api/v1/assignments` | Assign asset to employee |
| GET | `/api/v1/assignments` | List assignments |
| GET | `/api/v1/assignments/{id}` | Get assignment |
| GET | `/api/v1/assignments/employees/{id}/history` | Employee assignment history |
| GET | `/api/v1/assignments/assets/{id}/history` | Asset assignment history |
| PATCH | `/api/v1/assignments/{id}/return` | Return asset |

## Tests

Tests need a separate database named `asset_management_test`:

```bash
docker compose exec db createdb -U asset_user asset_management_test
pytest
```
