<#
.SYNOPSIS
    Initializes local development environments for backend, web, and mobile.
#>

Write-Host "Setting up Campus Infrastructure Intelligence Platform..." -ForegroundColor Cyan

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created root .env from .env.example"
}

if (-not (Test-Path "backend/.env")) {
    Copy-Item "backend/.env.example" "backend/.env"
    Write-Host "Created backend/.env from backend/.env.example"
}

if (-not (Test-Path "apps/web/.env")) {
    Copy-Item "apps/web/.env.example" "apps/web/.env"
    Write-Host "Created apps/web/.env from apps/web/.env.example"
}

Write-Host "Setup scaffold complete. Next: install dependencies inside backend/, apps/web/, and apps/mobile/." -ForegroundColor Green
