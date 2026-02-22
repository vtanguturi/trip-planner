"""
Delivery — Cadence Scheduler
=============================
Manages how often the polling + agent loop runs.
Uses APScheduler locally.

Contract: start_scheduler(job_fn, interval_hours) -> None
"""


def start_scheduler(job_fn, interval_hours: int = 24) -> None:
    # TODO: configure APScheduler
    raise NotImplementedError
