"""Business logic for user management and role updates."""

import uuid

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.permissions import UserRole
from app.core.security import hash_password
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate, UserProfileUpdate


async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    """Fetch a user by normalized email."""
    result = await db.execute(select(User).where(User.email == email.strip().lower()))
    return result.scalar_one_or_none()


async def get_user_by_id(db: AsyncSession, user_id: uuid.UUID) -> User | None:
    """Fetch a user by UUID."""
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


async def list_users(
    db: AsyncSession,
    role: UserRole | None = None,
    is_active: bool | None = None,
    search: str | None = None,
) -> list[User]:
    """List users with optional role, active status, and text search filters."""
    stmt = select(User).order_by(User.created_at.desc())
    if role is not None:
        stmt = stmt.where(User.role == role)
    if is_active is not None:
        stmt = stmt.where(User.is_active == is_active)
    if search:
        term = f"%{search.strip()}%"
        stmt = stmt.where((User.full_name.ilike(term)) | (User.email.ilike(term)))

    result = await db.execute(stmt)
    return list(result.scalars().all())


async def create_user(db: AsyncSession, payload: UserCreate, force_role: UserRole | None = None) -> User:
    """Create a new user after checking email uniqueness."""
    normalized_email = payload.email.strip().lower()
    if await get_user_by_email(db, normalized_email) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    user = User(
        full_name=payload.full_name.strip(),
        email=normalized_email,
        password_hash=hash_password(payload.password),
        role=force_role if force_role is not None else payload.role,
        department=payload.department.strip() if payload.department else None,
        is_active=True,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def update_user_role(
    db: AsyncSession,
    user_id: uuid.UUID,
    new_role: UserRole,
) -> User:
    """Update a user's RBAC role and bump token_version so permissions refresh cleanly."""
    user = await get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    user.role = new_role
    user.token_version += 1
    await db.commit()
    await db.refresh(user)
    return user


async def update_user_status(
    db: AsyncSession,
    user_id: uuid.UUID,
    is_active: bool,
    actor_id: uuid.UUID,
) -> User:
    """Activate or deactivate a user account."""
    if user_id == actor_id and not is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot deactivate your own admin account.",
        )

    user = await get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    user.is_active = is_active
    if not is_active:
        user.token_version += 1
    await db.commit()
    await db.refresh(user)
    return user


async def update_user_profile(db: AsyncSession, user: User, payload: UserProfileUpdate) -> User:
    """Allow a user to update their own name or department."""
    if payload.full_name is not None:
        user.full_name = payload.full_name.strip()
    if payload.department is not None:
        user.department = payload.department.strip() or None
    await db.commit()
    await db.refresh(user)
    return user
