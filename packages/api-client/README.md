# Shared API Client

Typed TypeScript client and DTO contracts shared across `apps/web` and `apps/mobile`.

## Planned Structure

- `src/client.ts` — Axios/Fetch HTTP wrapper with JWT refresh handling
- `src/types/` — Shared domain interfaces (Assets, Reports, WorkOrders, Analytics)
- `src/endpoints/` — Typed endpoint helpers matching `/api/v1`
