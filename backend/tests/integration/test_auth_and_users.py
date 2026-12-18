"""Integration tests for authentication, token refresh, logout, and RBAC user endpoints."""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.permissions import UserRole
from app.core.security import hash_password
from app.modules.users.models import User


@pytest.mark.asyncio
async def test_register_login_me_refresh_and_logout(async_client: AsyncClient) -> None:
    # 1. Register new student account
    reg_res = await async_client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Aarav Sharma",
            "email": "aarav@campus.edu",
            "password": "Password123!",
            "department": "Computer Science",
        },
    )
    assert reg_res.status_code == 201
    reg_data = reg_res.json()
    assert reg_data["user"]["email"] == "aarav@campus.edu"
    assert reg_data["user"]["role"] == "student"
    assert "access_token" in reg_data
    assert "refresh_token" in reg_data

    # 2. Duplicate registration blocked
    dup_res = await async_client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Aarav Clone",
            "email": "aarav@campus.edu",
            "password": "Password123!",
        },
    )
    assert dup_res.status_code == 409

    # 3. Login with credentials
    login_res = await async_client.post(
        "/api/v1/auth/login",
        json={"email": "aarav@campus.edu", "password": "Password123!"},
    )
    assert login_res.status_code == 200
    tokens = login_res.json()

    # 4. Read /auth/me
    me_res = await async_client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert me_res.status_code == 200
    assert me_res.json()["full_name"] == "Aarav Sharma"

    # 5. Refresh token
    refresh_res = await async_client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": tokens["refresh_token"]},
    )
    assert refresh_res.status_code == 200
    new_tokens = refresh_res.json()

    # 6. Logout revokes active tokens
    logout_res = await async_client.post(
        "/api/v1/auth/logout",
        headers={"Authorization": f"Bearer {new_tokens['access_token']}"},
    )
    assert logout_res.status_code == 204

    stale_me_res = await async_client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {new_tokens['access_token']}"},
    )
    assert stale_me_res.status_code == 401


@pytest.mark.asyncio
async def test_rbac_user_management(async_client: AsyncClient, db_session: AsyncSession) -> None:
    # Seed an admin and a student directly
    admin = User(
        full_name="Root Admin",
        email="root@campus.edu",
        password_hash=hash_password("AdminPass123!"),
        role=UserRole.ADMIN,
        department="Facilities",
    )
    student = User(
        full_name="Priya Patel",
        email="priya@campus.edu",
        password_hash=hash_password("StudentPass123!"),
        role=UserRole.STUDENT,
        department="ECE",
    )
    db_session.add_all([admin, student])
    await db_session.commit()
    await db_session.refresh(student)

    student_login = await async_client.post(
        "/api/v1/auth/login",
        json={"email": "priya@campus.edu", "password": "StudentPass123!"},
    )
    student_token = student_login.json()["access_token"]

    # Student cannot list users or change roles
    forbidden_list = await async_client.get(
        "/api/v1/users",
        headers={"Authorization": f"Bearer {student_token}"},
    )
    assert forbidden_list.status_code == 403

    # Admin can list users and promote student to technician
    admin_login = await async_client.post(
        "/api/v1/auth/login",
        json={"email": "root@campus.edu", "password": "AdminPass123!"},
    )
    admin_token = admin_login.json()["access_token"]

    users_res = await async_client.get(
        "/api/v1/users",
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert users_res.status_code == 200
    assert len(users_res.json()) == 2

    promote_res = await async_client.patch(
        f"/api/v1/users/{student.id}/role",
        json={"role": "technician"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert promote_res.status_code == 200
    assert promote_res.json()["role"] == "technician"
