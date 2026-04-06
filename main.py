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
app.include_router(members_router, prefix="/members", tags=["Members"], dependencies=[Depends(get_current_member)])
app.include_router(tasks_router, prefix="/tasks", dependencies=[Depends(get_current_member)], tags=["Tasks"])


@app.get("/", tags=["Root"])
async def root():
    return {"message": "Welcome to NexLedger API"}
