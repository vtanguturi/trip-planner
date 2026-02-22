"""
Config — Environment-Aware Settings
=====================================
All secrets and environment-specific values live here.
Never hardcode values — always read from environment variables.

Local: copy .env.example to .env.local and fill in values.
Cloud (Phase 2): values injected via AWS Secrets Manager / Lambda env vars.
"""
import os
from dotenv import load_dotenv

load_dotenv(".env.local")

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./trip_planner.db")

# Frontend
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

# LLM
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-opus-4-6")

# Polling APIs (add keys as integrations are built)
AMADEUS_API_KEY = os.getenv("AMADEUS_API_KEY", "")
AMADEUS_API_SECRET = os.getenv("AMADEUS_API_SECRET", "")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
TICKETMASTER_API_KEY = os.getenv("TICKETMASTER_API_KEY", "")

# Scheduler
POLLING_INTERVAL_HOURS = int(os.getenv("POLLING_INTERVAL_HOURS", "24"))
