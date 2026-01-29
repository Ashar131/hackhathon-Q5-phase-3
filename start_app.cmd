@echo off
REM Batch script to start Todo AI Chatbot Application

echo Starting Todo AI Chatbot Application...

REM Start backend in a separate window
echo Starting backend server...
start cmd /k "cd /d backend && python run_chatbot.py"

REM Wait a bit for backend to start
timeout /t 5 /nobreak >nul

REM Start frontend in a separate window
echo Starting frontend server...
start cmd /k "cd /d frontend && npm run dev"

echo Both servers started. Close this window to stop the applications.
pause