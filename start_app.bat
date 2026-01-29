#!/bin/bash
# Startup script for Todo AI Chatbot

echo "Starting Todo AI Chatbot Application..."

# Start backend in the background
echo "Starting backend server..."
cd backend
python run_chatbot.py &
BACKEND_PID=$!

# Give backend a moment to start
sleep 3

# Start frontend
echo "Starting frontend server..."
cd ../frontend
npm run dev

# Kill backend when frontend stops
kill $BACKEND_PID 2>/dev/null