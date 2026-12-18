"""API v1 root router aggregating domain module routers."""

from fastapi import APIRouter

from app.db.session import check_db_connection
from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as users_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(users_router)


@api_router.get("/status", tags=["status"])
async def api_status() -> dict[str, str]:
    """API v1 readiness status."""
    return {"api_version": "v1", "status": "ready"}


@api_router.get("/health/db", tags=["health"])
async def db_health() -> dict[str, str | bool]:
    """Verify PostgreSQL database connectivity."""
    connected = await check_db_connection()
    return {
        "database_connected": connected,
        "status": "ok" if connected else "unavailable",
    }
