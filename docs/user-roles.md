# User Roles & Permissions (RBAC)

| Role | Primary Client | Core Capabilities |
| :--- | :--- | :--- |
| **Student** | Mobile App | Scan asset QR, submit issue reports with photos, view own report status, verify resolved fixes |
| **Faculty / Lab In-Charge** | Mobile + Web | All Student capabilities + view room/lab asset health, flag urgent class-blocking issues |
| **Maintenance Technician** | Mobile + Web | View assigned work orders, claim open tickets, log parts/notes, upload repair evidence photos |
| **Maintenance Supervisor** | Web Dashboard | Triage AI-flagged reports, merge/confirm duplicates, assign technicians, audit evidence, view SLA metrics |
| **Campus Admin** | Web Dashboard | Manage campuses/buildings/rooms, register & print QR assets, manage users/roles, view predictive analytics |

## Permission Enforcement
- Enforced centrally via FastAPI dependencies in `backend/app/core/permissions.py`.
- All queries are tenant-scoped by `campus_id` so the platform can scale from one pilot department to multiple institutions.
