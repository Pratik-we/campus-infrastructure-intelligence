"""User management & RBAC API routes."""

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.dependencies import get_current_active_user, require_roles
from app.core.permissions import UserRole
from app.db.session import get_db
from app.modules.users.models import User
from app.modules.users.schemas import (
    UserCreate,
    UserProfileUpdate,
    UserRead,
    UserRoleUpdate,
    UserStatusUpdate,
)
from app.modules.users.service import (
    create_user,
    get_user_by_id,
    list_users,
    update_user_profile,
    update_user_role,
    update_user_status,
)

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
async def get_users(
    role: UserRole | None = Query(default=None),
    is_active: bool | None = Query(default=None),
    search: str | None = Query(default=None),
    _: User = Depends(require_roles(UserRole.ADMIN, UserRole.SUPERVISOR)),
    db: AsyncSession = Depends(get_db),
) -> list[User]:
    """List users (Admin & Supervisor only)."""
    return await list_users(db, role=role, is_active=is_active, search=search)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def admin_create_user(
    payload: UserCreate,
    _: User = Depends(require_roles(UserRole.ADMIN)),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Create a user with an explicit role (Admin only)."""
    return await create_user(db, payload)


@router.patch("/me", response_model=UserRead)
async def update_own_profile(
    payload: UserProfileUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Update the authenticated user's own profile."""
    return await update_user_profile(db, current_user, payload)


@router.get("/{user_id}", response_model=UserRead)
async def get_user(
    user_id: uuid.UUID,
    _: User = Depends(require_roles(UserRole.ADMIN, UserRole.SUPERVISOR)),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Retrieve a user by ID (Admin & Supervisor only)."""
    user = await get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    return user


@router.patch("/{user_id}/role", response_model=UserRead)
async def change_user_role(
    user_id: uuid.UUID,
    payload: UserRoleUpdate,
    _: User = Depends(require_roles(UserRole.ADMIN)),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Update a user's RBAC role (Admin only)."""
    return await update_user_role(db, user_id, payload.role)


@router.patch("/{user_id}/status", response_model=UserRead)
async def change_user_status(
    user_id: uuid.UUID,
    payload: UserStatusUpdate,
    actor: User = Depends(require_roles(UserRole.ADMIN)),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Activate or deactivate a user account (Admin only)."""
    return await update_user_status(db, user_id, payload.is_active, actor_id=actor.id)
