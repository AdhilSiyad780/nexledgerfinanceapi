from fastapi import FastAPI, Depends
from core.db.connection import engine, Base

# Import all models so SQLAlchemy creates their tables
import core.db.members.models  # noqa: F401
import core.db.tasks.models    # noqa: F401

from members.router import router as members_router
from tasks.router import router as tasks_router
from core.auth.router import router as auth_router
from core.auth.dependencies import get_current_member
from core.seeder import seed_defaults

# Create all tables on startup, then seed default data
Base.metadata.create_all(bind=engine)
seed_defaults()

app = FastAPI(
    title="NexLedger API",
    description="A modular FastAPI application for task and member management with role-based access control",
    version="1.0.0",
)

# Include routers
# auth    → public  (login must be reachable without a token)
# members → public router handles its own per-route auth (POST /members/ is open for registration)
# tasks & access → fully protected at router level
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(members_router, prefix=# Application
APP_NAME=NexLedger

# Database
DB_URL=postgresql://nextledger_user:y9Ifba92Axe72MGhw8Og4lS8SIpqnJln@dpg-d79midua2pns73e76t40-a/nextledger
# Admin Member
ADMIN_NAME=Admin
ADMIN_EMAIL=admin@nexledger.io
ADMIN_PASSWORD=admin123

# Auditor Member
AUDITOR_NAME=Auditor
AUDITOR_EMAIL=auditor@nexledger.io
AUDITOR_PASSWORD=auditor123

# Viewer Member
VIEWER_NAME=Viewer
VIEWER_EMAIL=viewer@nexledger.io
VIEWER_PASSWORD=viewer123
"/members", tags=["Members"], dependencies=[Depends(get_current_member)])
app.include_router(tasks_router, prefix="/tasks", dependencies=[Depends(get_current_member)], tags=["Tasks"])


@app.get("/", tags=["Root"])
async def root():
    return {"message": "Welcome to NexLedger API"}
