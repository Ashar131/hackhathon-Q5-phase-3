"""
Configuration for Hugging Face Spaces deployment
"""
import os

# Use SQLite for Hugging Face free tier (external DB connections restricted on free tier)
if os.getenv("SPACE_ID") or os.getenv("HF_SPACE_ID"):  # Running on Hugging Face Spaces
    # Use SQLite database for free tier (persistent storage in space)
    DATABASE_URL = "sqlite:///./todo_app_hf.db"
    print("Running on Hugging Face Spaces - using local SQLite database")
else:
    # Use environment variable or default for local development
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")
    print(f"Running locally - using database: {DATABASE_URL}")

# Port configuration for Hugging Face Spaces
PORT = int(os.getenv("PORT", 7860))
HOST = "0.0.0.0"

print(f"Database URL: {DATABASE_URL}")
print(f"Listening on {HOST}:{PORT}")