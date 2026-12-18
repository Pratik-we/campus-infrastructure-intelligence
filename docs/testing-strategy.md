# Testing Strategy

## 1. Backend Testing (`backend/tests/`)
- **Unit Tests (`tests/unit/`)**:
  - AI classifier, duplicate similarity scoring, and priority prediction rules.
  - Work order state machine transitions (e.g., verifying `resolved` is rejected without completion evidence).
  - Permission checks per role.
- **Integration Tests (`tests/integration/`)**:
  - FastAPI `TestClient` / `httpx.AsyncClient` against an isolated PostgreSQL test database.
  - End-to-end API flows: QR scan → report creation → AI triage → work order assignment → evidence upload → verification.

## 2. Frontend Web & Mobile Testing
- **Web (`apps/web`)**: Component & state tests with Vitest + React Testing Library; type checking via `tsc --noEmit`.
- **Mobile (`apps/mobile`)**: Jest + React Native Testing Library for QR scan fallback, offline/retry handling, and report submission forms.

## 3. End-to-End Tests (`tests/e2e/`)
- Playwright browser suite covering Admin asset creation, QR generation, supervisor triage board, and analytics rendering against Docker Compose test stack.

## 4. Pilot Validation Checklist (Department Pilot)
- [ ] 20+ lab/classroom assets tagged with printed QR stickers.
- [ ] 5+ simulated student reports triaged without duplicate work orders.
- [ ] Technician completes repair with photo verification in < 60 seconds of app interaction.
- [ ] Analytics page surfaces top recurring failure asset accurately.
