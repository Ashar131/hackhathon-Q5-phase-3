from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import logging
import sys

# Load environment variables from .env file if python-dotenv is available
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("Environment variables loaded from .env file")
except ImportError:
    print("python-dotenv not installed, skipping .env file loading")
    pass

from api.tasks import router as tasks_router
from api.dashboard import router as dashboard_router
from api.chat import router as chat_router
from src.database.database import create_db_and_tables

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables
    try:
        logger.info("Initializing database...")
        create_db_and_tables()
        logger.info("Database initialized successfully.")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        # Continue without exiting to avoid hanging requests
        logger.warning("Continuing without database initialization...")

    yield

    # Cleanup code here if needed


app = FastAPI(title="Todo API", version="1.0.0", lifespan=lifespan)

# CORS middleware - in production, restrict origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
        "https://hackhathon-2-phase-2-uug4.vercel.app",  # Production Vercel frontend
        "https://*.vercel.app",  # Allow any Vercel subdomain
        "https://ashar0331222-phasees-02.hf.space",  # Our own Hugging Face Space (HTTPS)
        "http://ashar0331222-phasees-02.hf.space",   # Our own Hugging Face Space (HTTP) - Added for redirect prevention
        "https://huggingface.co"  # Allow Hugging Face domain
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tasks_router, prefix="/api/tasks", tags=["tasks"])
app.include_router(dashboard_router, prefix="/api/dashboard", tags=["dashboard"])
app.include_router(chat_router, prefix="/api", tags=["chat"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}