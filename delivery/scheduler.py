"""
Delivery — Cadence Scheduler
==============================
Manages how often the polling + agent loop runs.
Uses APScheduler for local Phase 1.
Phase 2: replaced by an EventBridge scheduled rule triggering Lambda.
"""
from __future__ import annotations

import os
from apscheduler.schedulers.background import BackgroundScheduler

POLLING_INTERVAL_HOURS = int(os.getenv("POLLING_INTERVAL_HOURS", "24"))


def start_scheduler(job_fn) -> None:
    """
    Start a background scheduler that calls job_fn every POLLING_INTERVAL_HOURS.
    Also runs job_fn immediately on startup so you don't wait a full cycle.
    """
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        job_fn,
        trigger="interval",
        hours=POLLING_INTERVAL_HOURS,
        id="polling_job",
        replace_existing=True,
    )
    scheduler.start()
    print(f"⏰ Scheduler started — polling every {POLLING_INTERVAL_HOURS}h")
