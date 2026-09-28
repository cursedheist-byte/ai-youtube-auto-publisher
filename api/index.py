"""Vercel serverless entrypoint for the AI YouTube Auto Publisher backend.

Why this file exists
--------------------
Vercel's Python runtime auto-detects `app/main.py` only when the FastAPI app
lives at the repository root. This backend is a `backend/` subproject, so we
re-export the app from a root-level module and let `vercel.json` route all
traffic here.

The in-process APScheduler in `app.main` cannot fire on a serverless host --
there is no always-on process between invocations. Scheduling is handled by the
idempotent external tick endpoint instead:

    GET /api/scheduler/tick   (header: X-Cron-Key: <CRON_SECRET>)

Point Vercel Cron or any external pinger at it every 5-10 minutes. Each call
recomputes which anchor slots are due and claims them idempotently, so missed
slots are caught up exactly once and no upload can be duplicated.
"""

import sys
from pathlib import Path

# Vercel may not put the project root on sys.path when the app lives one level
# down, so make the import deterministic.
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from app.main import app  # noqa: E402,F401

__all__ = ["app"]
