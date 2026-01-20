#!/bin/bash
# startup.sh - Optimized startup script for Hugging Face Spaces

echo "Starting FastAPI application on Hugging Face Spaces..."
echo "Port: ${PORT:-7860}"

# Set environment for production
export PYTHONPATH="${PYTHONPATH}:."

# Run the application with optimized settings
# Enable CORS preflight handling by increasing timeout
exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-7860} --workers 1 --timeout-keep-alive 30 --timeout-header 60