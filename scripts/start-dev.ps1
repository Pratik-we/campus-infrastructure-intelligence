<#
.SYNOPSIS
    Starts local development services (PostgreSQL, FastAPI backend, and Web frontend).
#>

Write-Host "Starting PostgreSQL via Docker Compose..." -ForegroundColor Cyan
docker compose up -d postgres

Write-Host "To run Backend: cd backend; uvicorn app.main:app --reload" -ForegroundColor Yellow
Write-Host "To run Web:     cd apps/web; npm run dev" -ForegroundColor Yellow
Write-Host "To run Mobile:  cd apps/mobile; npx expo start" -ForegroundColor Yellow
