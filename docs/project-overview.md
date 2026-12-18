# Project Overview — Campus Infrastructure Intelligence Platform

## 1. Vision & Differentiation
The **Campus Infrastructure Intelligence Platform** is an AI-powered asset tracking, maintenance operations, and failure-intelligence system built for educational campuses (and extensible to hostels, offices, and institutions).

Unlike a basic complaint registration portal, the platform tracks the **entire operational lifecycle**:

1. **Identify**: Register every campus asset (projectors, lab instruments, Wi-Fi access points, AC units, electrical panels) with a unique QR code tied to a physical location hierarchy (`Campus → Building → Floor → Room`).
2. **Report**: Students and faculty scan an asset's QR code on the mobile app to submit structured issue reports with photos in under 30 seconds.
3. **Understand**: AI automatically classifies the issue category, detects duplicate or near-duplicate reports on the same asset/location, and predicts priority/urgency.
4. **Resolve**: Maintenance supervisors and technicians receive real-time work orders via WebSockets, update progress, and log parts/time.
5. **Verify**: Repairs cannot be closed silently—technicians attach before/after photographic evidence and resolution notes, and reporters/supervisors can verify completion.
6. **Predict**: Analytics aggregate failure frequency, Mean Time to Repair (MTTR), repeat-breakdown assets, and seasonal/departmental maintenance patterns.

## 2. Solo Developer Execution Strategy (3–4 Months)

| Phase | Timeline | Milestone | Deliverable |
| :--- | :--- | :--- | :--- |
| **Phase 1: Foundation** | Weeks 1–3 | Auth, Location Hierarchy, Asset Registry & QR generation | PostgreSQL schema, FastAPI core, Admin web asset CRUD + QR printables |
| **Phase 2: Reporting & Work Orders** | Weeks 4–7 | Mobile QR scan + report flow, WebSocket work order board | Mobile reporting app, evidence uploads, technician work order lifecycle |
| **Phase 3: AI Intelligence** | Weeks 8–10 | Classification, duplicate detection, priority prediction | AI pipeline integrated into report ingestion & supervisor triage |
| **Phase 4: Analytics & Pilot** | Weeks 11–14 | Failure hotspot analytics, verification workflows, department pilot | Live pilot in 1 college department/lab, feedback loop & hardening |

## 3. Pilot Adoption Risk & Mitigation
- **Primary Risk**: Building a technically strong tool that campus maintenance staff do not adopt.
- **Mitigation**:
  - Start with **one college department or computer/electronics lab** (20–50 tagged assets).
  - Co-design technician screens to require minimal typing (1-tap status changes + photo upload).
  - Provide printable QR stickers and a zero-friction student reporting flow.
  - Validate turnaround time improvements with the department head before expanding campus-wide.
