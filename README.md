# NexLedger

A robust, modular FastAPI application for managing ledger entries and team members, featuring advanced access control, audit logging, and efficient data retrieval.

## Features

- **Modular Architecture**: Clean separation of concerns with `members`, `tasks`, and `core` modules
- **Decorator-based Access Control**: Granular Role-Based Access Control (RBAC) using a custom `GuardedRouter` and `@Guard(Resource, Action)` decorators.
- **Audit Fields & Soft Delete**: All models include `created_at`, `updated_at`, and `deleted_at` fields for tracking and safe data recovery.
- **Pagination, Filtering, and Search**: List endpoints support `limit`, `offset`, and full-text `search` across relevant fields.
- **Environment-based Seeding**: Automatically seeds initial members and ledger data based on `.env` configuration.

## Project Structure

```text
├── tasks/               # Ledger entry management module (routers, services, schemas)
├── members/             # Member management module (routers, services, schemas)
├── core/                # Shared logic and cross-cutting concerns
│   ├── access/          # Permissions, roles, and custom GuardedRouter
│   ├── auth/            # JWT authentication and dependencies
│   ├── db/              # Database models, repositories, and session management
│   └── seeder.py        # Automatic data seeding logic
├── .env                 # Environment configuration
├── main.py              # Application entry point and startup logic
└── requirements.txt     # Python dependencies
```

## Setup

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

## Environment Variables

Copy `.env` and adjust as needed:

```
APP_NAME=NexLedger
DB_URL=sqlite:///./nexledger.db

ADMIN_NAME=Admin
ADMIN_EMAIL=admin@nexledger.io
ADMIN_PASSWORD=admin123

AUDITOR_NAME=Auditor
AUDITOR_EMAIL=auditor@nexledger.io
AUDITOR_PASSWORD=auditor123

VIEWER_NAME=Viewer
VIEWER_EMAIL=viewer@nexledger.io
VIEWER_PASSWORD=viewer123
```

## Running

```bash
uvicorn main:app --reload
```

## API Documentation

Once running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Default Credentials (Seeded)

| Role    | Email                    | Password   |
|---------|--------------------------|------------|
| Admin   | admin@nexledger.io       | admin123   |
| Auditor | auditor@nexledger.io     | auditor123 |
| Viewer  | viewer@nexledger.io      | viewer123  |

## Roles & Permissions

| Resource | Action | viewer | auditor | admin |
|----------|--------|--------|---------|-------|
| Overview | Read   | ✓      | ✓       | ✓     |
| Ledger   | Read   |        | ✓       | ✓     |
| Ledger   | Create |        |         | ✓     |
| Ledger   | Update |        |         | ✓     |
| Ledger   | Delete |        |         | ✓     |
| Member   | Read   |        | ✓       | ✓     |
| Member   | Create |        |         | ✓     |
| Member   | Update |        |         | ✓     |
| Member   | Delete |        |         | ✓     |
| Reports  | Read   |        | ✓       | ✓     |
