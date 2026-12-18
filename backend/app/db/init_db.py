"""Database initialization and idempotent initial admin bootstrap."""

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.permissions import UserRole
from app.core.security import hash_password
from app.db.base import Base
from app.db.session import AsyncSessionLocal, engine
from app.modules.users.models import User  # noqa: F401  (registers table metadata)

logger = logging.getLogger(__name__)


async def seed_initial_admin(db: AsyncSession) -> User | None:
    """Create the configured initial admin user if it does not already exist."""
    email = settings.FIRST_ADMIN_EMAIL.strip().lower()
    if not email:
        return None

    result = await db.execute(select(User).where(User.email == email))
    existing = result.scalar_one_or_none()
    if existing is not None:
        return existing

    admin_user = User(
        full_name=settings.FIRST_ADMIN_NAME,
        email=email,
        password_hash=hash_password(settings.FIRST_ADMIN_PASSWORD),
        role=UserRole.ADMIN,
        department="Administration",
        is_active=True,
    )
    db.add(admin_user)
    await db.commit()
    await db.refresh(admin_user)
    logger.info("Seeded initial admin user: %s", email)
    return admin_user


async def init_db() -> None:
    """Create database tables from registered SQLAlchemy metadata and seed initial admin."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        await seed_initial_admin(session)
