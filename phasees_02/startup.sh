#!/bin/bash
# startup.sh - Optimized startup script for Hugging Face Spaces

echo "Starting FastAPI application on Hugging Face Spaces..."
echo "Port: ${PORT:-7860}"

# Set environment for production
export PYTHONPATH="${PYTHONPATH}:."

# Check if required files exist
if [ ! -f "main.py" ]; then
    echo "ERROR: main.py not found!"
    exit 1
fi

if [ ! -f "requirements-hf.txt" ]; then
    echo "ERROR: requirements-hf.txt not found!"
    exit 1
fi

echo "Installing any missing dependencies..."
pip install --upgrade pip
pip install -r requirements-hf.txt

echo "Starting the application..."
# Run the application with optimized settings
# Enable CORS preflight handling by increasing timeout
exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-7860} --workers 1 --timeout-keep-alive 30 --timeout-header 60 --log-level info