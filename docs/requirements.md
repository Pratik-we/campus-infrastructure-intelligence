# Software Requirements Specification

## 1. Functional Requirements

### 1.1 Authentication & Access Control (`FR-AUTH`)
- `FR-AUTH-01`: Users register/login using institutional email and password (JWT access + refresh tokens).
- `FR-AUTH-02`: Role-Based Access Control (RBAC) enforcing `student`, `faculty`, `technician`, `supervisor`, and `admin` permissions.

### 1.2 Campus, Location & Asset Registry (`FR-ASSET`)
- `FR-ASSET-01`: Admins define multi-level location hierarchies: `Campus → Building → Floor → Room`.
- `FR-ASSET-02`: Admins register assets with unique `asset_code`, category, model, serial number, warranty expiry, and assigned room.
- `FR-ASSET-03`: System generates a scannable QR code payload/image per asset linking directly to its asset profile and report screen.
- `FR-ASSET-04`: Each asset maintains a chronological maintenance & failure history timeline.

### 1.3 Mobile Issue Reporting (`FR-REPORT`)
- `FR-REPORT-01`: Users scan an asset QR code (or select location + asset manually) to initiate a report.
- `FR-REPORT-02`: Reports capture title/summary, description, severity perception, and up to 3 photos.
- `FR-REPORT-03`: Reporters receive real-time status notifications (`submitted → triaged → in_progress → resolved → verified`).

### 1.4 AI Triage & Intelligence (`FR-AI`)
- `FR-AI-01`: Automatically classify incoming reports into infrastructure categories (`electrical`, `network_wifi`, `av_projector`, `lab_equipment`, `plumbing`, `hvac`, `furniture_civil`, `other`).
- `FR-AI-02`: Detect open duplicate/related reports for the same asset or room within a configurable time window and suggest linking/merging.
- `FR-AI-03`: Predict priority score (`low`, `medium`, `high`, `critical`) using text signals, asset criticality, and historical failure frequency.

### 1.5 Work Orders & Verification (`FR-WO`)
- `FR-WO-01`: Triaged reports convert into (or attach to) a `WorkOrder` assigned to a technician or team.
- `FR-WO-02`: Technicians update work order status (`assigned`, `in_progress`, `on_hold`, `resolved`), log root cause, parts replaced, and time spent.
- `FR-WO-03`: Marking a work order `resolved` requires at least one completion evidence photo and resolution note.
- `FR-WO-04`: Reporters or supervisors can verify completion (`verified`) or reopen with reason (`reopened`).

### 1.6 Analytics & Failure Prediction (`FR-ANALYTICS`)
- `FR-ANALYTICS-01`: Dashboard displays open vs. resolved tickets, SLA breaches, and Mean Time to Repair (MTTR) by building/category.
- `FR-ANALYTICS-02`: Identify recurring failure assets (assets exceeding threshold breakdowns in 30/90 days) and flag them for preventive inspection or replacement.

## 2. Non-Functional Requirements
- **Performance**: API p95 response time < 300ms for standard CRUD; AI classification/deduplication completes asynchronously or within < 1.5s.
- **Real-Time**: WebSocket broadcasts status changes and new critical work orders to connected dashboard/mobile clients within 2 seconds.
- **Reliability**: PostgreSQL transactional integrity for report-to-work-order state transitions; idempotent duplicate linking.
- **Security**: Bcrypt/Argon2 password hashing, short-lived JWTs, strict server-side RBAC, validated media upload types/sizes.
- **Portability**: Containerized via Docker Compose for local development and cloud deployment (Render/Railway/AWS/GCP).
