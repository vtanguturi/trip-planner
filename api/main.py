"""
API — FastAPI App
==================
Runs locally via: uvicorn api.main:app --reload --port 8000
Phase 2: Mangum handler added here for Lambda.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import profile, wishlist, suggestions, polling
import os

app = FastAPI(title="Trip Planner API", version="0.1.0")

# CORS — reads allowed origin from env so local and cloud work identically
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(profile.router, prefix="/profile", tags=["profile"])
app.include_router(wishlist.router, prefix="/wishlist", tags=["wishlist"])
app.include_router(suggestions.router, prefix="/suggestions", tags=["suggestions"])
app.include_router(polling.router, prefix="/polling", tags=["polling"])


@app.get("/health")
def health():
    return {"status": "ok"}
