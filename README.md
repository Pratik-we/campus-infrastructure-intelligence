# Campus Infrastructure Intelligence Platform

An AI-powered platform that monitors campus infrastructure, manages maintenance operations, and identifies recurring equipment failures across the full asset lifecycle:

**Identify → Report → Understand → Resolve → Verify → Predict**

1. **Identify**: Register campus assets (lab equipment, projectors, Wi-Fi APs, electrical panels, HVAC) using QR codes.
2. **Report**: Students and staff report issues quickly via the mobile app by scanning an asset QR code.
3. **Understand**: AI models classify issue categories, detect duplicate reports, and predict priority/SLA urgency.
4. **Resolve**: Maintenance staff receive, claim, and execute structured work orders with real-time WebSocket updates.
5. **Verify**: Repair completion requires photographic evidence and technician notes, closing the loop transparently.
6. **Predict**: Analytics identify recurring failure hotspots, mean time to repair (MTTR), and preventive maintenance patterns.

## Tech Stack

- **Web Dashboard**: React + TypeScript + Vite
- **Mobile App**: React Native (Expo Router) + TypeScript
- **Backend API**: Python + FastAPI + WebSockets
- **Database**: PostgreSQL
- **AI / ML**: Python (scikit-learn / sentence embeddings / heuristics pipeline)
- **Infrastructure**: Docker & Docker Compose

## Repository Structure

```text
campus-infrastructure-intelligence/
├── apps/
│   ├── web/          # Admin, facility manager & technician web dashboard
│   └── mobile/       # Student & technician React Native mobile client
├── backend/          # FastAPI backend, modular domain services & AI pipeline
├── packages/         # Shared TypeScript API client & contracts
├── database/         # Seed scripts and sample campus datasets
├── docs/             # Software blueprint, architecture, schema & AI docs
├── infra/            # Docker & cloud deployment configurations
├── scripts/          # Local setup, dev startup & seeding scripts
└── tests/            # End-to-end test suites
```

## Documentation Blueprint

Start with the software blueprint in [`docs/`](docs/):
- [Project Overview](docs/project-overview.md)
- [Problem Statement](docs/problem-statement.md)
- [Requirements](docs/requirements.md)
- [System Architecture](docs/architecture.md)
- [Database Design](docs/database-design.md)
- [API Documentation](docs/api-documentation.md)
- [User Roles & Permissions](docs/user-roles.md)
- [AI Model Documentation](docs/ai-model-documentation.md)
- [Testing Strategy](docs/testing-strategy.md)

## Quick Start (Development)

```powershell
# 1. Copy environment variables
Copy-Item .env.example .env

# 2. Start PostgreSQL and Backend via Docker Compose
docker compose up -d postgres

# 3. Run initial setup (PowerShell)
.\scripts\setup.ps1
```
