"""Unit tests for password hashing, JWT tokens, and RBAC permissions."""

from app.core.permissions import UserRole, has_permission
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)


def test_password_hashing_roundtrip() -> None:
    hashed = hash_password("SecurePass123!")
    assert hashed != "SecurePass123!"
    assert verify_password("SecurePass123!", hashed) is True
    assert verify_password("WrongPass", hashed) is False


def test_jwt_access_and_refresh_tokens() -> None:
    access = create_access_token(subject="user-123", role="student", token_version=2)
    refresh = create_refresh_token(subject="user-123", token_version=2)

    access_payload = decode_token(access)
    assert access_payload["sub"] == "user-123"
    assert access_payload["role"] == "student"
    assert access_payload["type"] == "access"
    assert access_payload["ver"] == 2

    refresh_payload = decode_token(refresh)
    assert refresh_payload["sub"] == "user-123"
    assert refresh_payload["type"] == "refresh"
    assert refresh_payload["ver"] == 2


def test_rbac_permissions() -> None:
    assert has_permission(UserRole.STUDENT, "reports:create") is True
    assert has_permission(UserRole.STUDENT, "work_orders:assign") is False
    assert has_permission(UserRole.SUPERVISOR, "work_orders:assign") is True
    assert has_permission(UserRole.ADMIN, "anything:at_all") is True
