"""Seed script for initializing tables and the default admin user."""

import asyncio
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "backend"))

from app.db.init_db import init_db  # noqa: E402


async def seed() -> None:
    await init_db()
    print("Database schema initialized and initial admin user verified.")


if __name__ == "__main__":
    asyncio.run(seed())
