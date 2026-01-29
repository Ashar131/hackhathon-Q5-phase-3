@echo off
echo Starting Todo AI Chatbot Backend Server...
cd /d "C:\Users\ASHAR HUSSAIN\Desktop\HACKHATON\hackhathon 2\phase 03\backend"
echo Current directory: %cd%
echo Starting server on port 8000...
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
pause