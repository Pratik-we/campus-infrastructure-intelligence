# Database Design (PostgreSQL)

## 1. Entity-Relationship Overview

```mermaid
erDiagram
    CAMPUSES ||--o{ BUILDINGS : contains
    BUILDINGS ||--o{ LOCATIONS : contains
    LOCATIONS ||--o{ ASSETS : houses
    USERS ||--o{ REPORTS : submits
    ASSETS ||--o{ REPORTS : receives
    WORK_ORDERS ||--o{ REPORTS : groups
    USERS ||--o{ WORK_ORDERS : assigned_to
    ASSETS ||--o{ WORK_ORDERS : targets
    WORK_ORDERS ||--o{ MAINTENANCE_LOGS : records
    WORK_ORDERS ||--o{ EVIDENCE_FILES : verified_by
```

## 2. Core Tables

### `campuses`, `buildings`, `locations`
- `campuses`: `id (UUID PK)`, `name`, `code`, `timezone`, `created_at`
- `buildings`: `id (UUID PK)`, `campus_id (FK)`, `name`, `code`
- `locations`: `id (UUID PK)`, `building_id (FK)`, `floor`, `room_number`, `room_type` (`lab`, `classroom`, `hostel`, `corridor`, `office`)

### `users`
- `id (UUID PK)`, `campus_id (FK)`, `full_name`, `email (UNIQUE)`, `password_hash`, `role` (`student`, `faculty`, `technician`, `supervisor`, `admin`), `department`, `is_active`, `created_at`

### `assets`
- `id (UUID PK)`, `campus_id (FK)`, `location_id (FK)`, `asset_code (UNIQUE)`, `qr_token (UNIQUE)`, `name`, `category`, `manufacturer`, `model_number`, `serial_number`, `criticality` (`low`, `medium`, `high`, `critical`), `status` (`operational`, `degraded`, `under_maintenance`, `out_of_service`), `installed_at`, `warranty_until`, `created_at`

### `reports`
- `id (UUID PK)`, `asset_id (FK NULLABLE)`, `location_id (FK)`, `reporter_id (FK)`, `work_order_id (FK NULLABLE)`, `title`, `description`, `ai_category`, `ai_confidence`, `ai_priority`, `duplicate_of_report_id (FK NULLABLE)`, `similarity_score`, `status` (`submitted`, `triaged`, `duplicate`, `in_progress`, `resolved`, `verified`, `reopened`), `created_at`, `updated_at`

### `work_orders`
- `id (UUID PK)`, `campus_id (FK)`, `asset_id (FK NULLABLE)`, `location_id (FK)`, `assigned_to_id (FK NULLABLE)`, `created_by_id (FK)`, `priority` (`low`, `medium`, `high`, `critical`), `status` (`open`, `assigned`, `in_progress`, `on_hold`, `resolved`, `verified`, `reopened`), `due_at`, `resolved_at`, `verified_at`, `created_at`

### `maintenance_logs` & `evidence_files`
- `maintenance_logs`: `id (UUID PK)`, `work_order_id (FK)`, `actor_id (FK)`, `action`, `notes`, `parts_used (JSONB)`, `time_spent_minutes`, `created_at`
- `evidence_files`: `id (UUID PK)`, `report_id (FK NULLABLE)`, `work_order_id (FK NULLABLE)`, `uploaded_by_id (FK)`, `stage` (`report_before`, `repair_after`), `file_url`, `mime_type`, `created_at`

### `notifications`
- `id (UUID PK)`, `user_id (FK)`, `type`, `title`, `body`, `payload (JSONB)`, `is_read`, `created_at`

## 3. Indexing Strategy
- Composite index on `reports (asset_id, status, created_at DESC)` for fast duplicate-window lookups.
- Composite index on `work_orders (campus_id, status, priority)` for technician/supervisor queues.
- Unique index on `assets (qr_token)` for sub-millisecond QR scan resolution.
