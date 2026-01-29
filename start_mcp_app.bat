@echo off
echo Starting Todo AI Chatbot Application with MCP Server...

echo Starting backend with integrated MCP server...
start "Backend-MCP" cmd /k "cd /d C:\Users\ASHAR HUSSAIN\Desktop\HACKHATON\hackhathon 2\phase 03\backend && python run_chatbot.py"

timeout /t 5 /nobreak >nul

echo Starting frontend server...
start "Frontend" cmd /k "cd /d C:\Users\ASHAR HUSSAIN\Desktop\HACKHATON\hackhathon 2\phase 03\frontend && npm run dev"

echo.
echo Application started successfully!
echo.
echo MCP Server: http://localhost:3001 (TCP)
echo FastAPI Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Note: The MCP server is integrated into the backend and runs on port 3001.
echo The AI chatbot can now use MCP tools to manage tasks.
pause