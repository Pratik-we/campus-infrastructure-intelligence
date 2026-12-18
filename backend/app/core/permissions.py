"""Role-based access control definitions and permission helpers."""

from enum import StrEnum


class UserRole(StrEnum):
    STUDENT = "student"
    FACULTY = "faculty"
    TECHNICIAN = "technician"
    SUPERVISOR = "supervisor"
    ADMIN = "admin"


ROLE_PERMISSIONS: dict[UserRole, set[str]] = {
    UserRole.STUDENT: {
        "reports:create",
        "reports:read_own",
        "reports:verify_own",
        "assets:scan",
    },
    UserRole.FACULTY: {
        "reports:create",
        "reports:read_own",
        "reports:verify_own",
        "assets:scan",
        "assets:read",
    },
    UserRole.TECHNICIAN: {
        "work_orders:read",
        "work_orders:update",
        "maintenance:log",
        "assets:read",
    },
    UserRole.SUPERVISOR: {
        "reports:read_all",
        "reports:triage",
        "work_orders:create",
        "work_orders:assign",
        "work_orders:verify",
        "users:read",
        "analytics:read",
    },
    UserRole.ADMIN: {"*"},
}


def has_permission(role: UserRole, permission: str) -> bool:
    """Return True if the role grants the requested permission."""
    perms = ROLE_PERMISSIONS.get(role, set())
    return "*" in perms or permission in perms
