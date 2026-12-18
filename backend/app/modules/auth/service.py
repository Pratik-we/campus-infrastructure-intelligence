"""Authentication service handling registration, login, token refresh, and logout."""

import uuid

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.permissions import UserRole
from app.core.security import (
    JWTError,
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_password,
)
from app.modules.auth.schemas import LoginRequest, RegisterRequest, TokenResponse
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate, UserRead
from app.modules.users.service import create_user, get_user_by_email, get_user_by_id


def _build_token_response(user: User) -> TokenResponse:
    access_token = create_access_token(
        subject=str(user.id),
        role=user.role.value,
        token_version=user.token_version,
    )
    refresh_token = create_refresh_token(
        subject=str(user.id),
        token_version=user.token_version,
    )
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserRead.model_validate(user),
    )


async def register_user(db: AsyncSession, payload: RegisterRequest) -> TokenResponse:
    """Register a new standard campus user (always defaults to student role)."""
    user = await create_user(
        db,
        UserCreate(
            full_name=payload.full_name,
            email=payload.email,
            password=payload.password,
            department=payload.department,
            role=UserRole.STUDENT,
        ),
        force_role=UserRole.STUDENT,
    )
    return _build_token_response(user)


async def authenticate_user(db: AsyncSession, payload: LoginRequest) -> TokenResponse:
    """Verify credentials and issue JWT access + refresh tokens."""
    user = await get_user_by_email(db, payload.email)
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive.",
        )
    return _build_token_response(user)


async def refresh_session(db: AsyncSession, refresh_token: str) -> TokenResponse:
    """Validate a refresh token and issue fresh access + refresh tokens."""
    invalid_token_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired refresh token.",
    )
    try:
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise invalid_token_error
        user_id = uuid.UUID(str(payload.get("sub")))
        token_ver = payload.get("ver")
    except (JWTError, ValueError):
        raise invalid_token_error

    user = await get_user_by_id(db, user_id)
    if user is None or not user.is_active or user.token_version != token_ver:
        raise invalid_token_error

    return _build_token_response(user)


async def logout_user(db: AsyncSession, user: User) -> None:
    """Invalidate active tokens for the user by incrementing token_version."""
    user.token_version += 1
    await db.commit()
