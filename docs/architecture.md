# System Architecture

## 1. High-Level Overview
The system follows a **modular monolith** architecture on the backend (FastAPI) paired with two TypeScript clients (React Web Dashboard and React Native Expo Mobile App) sharing contracts via `packages/api-client`.

```mermaid
flowchart LR
    Mobile["React Native Mobile App\n(Students & Technicians)"] -->|REST + JWT / WS| API["FastAPI Backend\n(Modular Monolith)"]
    Web["React + TS Web Dashboard\n(Admins, Supervisors, Analytics)"] -->|REST + JWT / WS| API
    API --> AI["AI Pipeline\n(Classifier, Dedup, Priority)"]
    API --> Workers["Background Tasks\n(Notifications, Analytics Rollups)"]
    API --> PG[("PostgreSQL\nCore Relational Store")]
    API --> Storage["Object Storage / Local Media\n(Report & Verification Photos)"]
```

## 2. Architectural Layers (Backend)
1. **API Layer (`app/api/v1/`)**: HTTP route aggregation, WebSocket endpoints, request validation, auth/RBAC dependencies.
2. **Core Layer (`app/core/`)**: Settings management, JWT security, permission guards, structured logging.
3. **Domain Modules (`app/modules/`)**: Self-contained vertical slices (`auth`, `users`, `campuses`, `locations`, `assets`, `reports`, `work_orders`, `maintenance`, `notifications`, `analytics`, `ai`). Each module owns its SQLAlchemy models, Pydantic schemas, repository/service logic, and routes.
4. **AI Services (`app/modules/ai/`)**: Encapsulated inference interfaces so initial TF-IDF/embedding/heuristic models can be upgraded to fine-tuned transformers without changing API contracts.
5. **Workers (`app/workers/`)**: Async background jobs for heavy AI similarity scans, email/push notifications, and periodic recurring-failure aggregation.

## 3. Lifecycle State Machine

```text
Report:     SUBMITTED ──► TRIAGED ──► LINKED_TO_WO ──► RESOLVED ──► VERIFIED (or REOPENED)
WorkOrder:  OPEN ──► ASSIGNED ──► IN_PROGRESS ──► RESOLVED (requires evidence) ──► VERIFIED
```

## 4. Real-Time Event Flow (WebSockets)
- Channels scoped by `campus_id` and `role` (e.g., `ws/campuses/{campus_id}/updates`).
- Events emitted on:
  - `report.created` (triggers live supervisor feed)
  - `work_order.assigned` / `work_order.status_changed`
  - `asset.recurring_alert` (when failure threshold is crossed)
