@echo off
echo Starting Todo AI Chatbot Application...

echo Starting backend server...
start "Backend" cmd /k "cd /d C:\Users\ASHAR HUSSAIN\Desktop\HACKHATON\hackhathon 2\phase 03\backend && python -m uvicorn main:app --reload --port 8000"

timeout /t 5 /nobreak >nul

echo Starting frontend server...
start "Frontend" cmd /k "cd /d C:\Users\ASHAR HUSSAIN\Desktop\HACKHATON\hackhathon 2\phase 03\frontend && npm run dev"

echo Both servers started. Access the application at http://localhost:3000
pause