"""
API — FastAPI App
==================
Runs locally via: uvicorn api.main:app --reload --port 8000
Phase 2: add Mangum handler here for Lambda deployment.
"""
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import profile, wishlist, suggestions, polling
from db.init_db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Trip Planner API", version="0.1.0", lifespan=lifespan)

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(profile.router,     prefix="/api/profile",     tags=["profile"])
app.include_router(wishlist.router,    prefix="/api/wishlist",    tags=["wishlist"])
app.include_router(suggestions.router, prefix="/api/suggestions", tags=["suggestions"])
app.include_router(polling.router,     prefix="/api/polling",     tags=["polling"])


@app.get("/health")
def health():
    return {"status": "ok"}
