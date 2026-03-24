@echo off
echo Starting Student Analytics System...

:: Start Backend
start "Backend Server" cmd /k "backend\venv\Scripts\activate & uvicorn main:app --reload"

:: Wait for backend to initialize (approx 5 seconds)
timeout /t 5

:: Start Frontend Server
start "Frontend Server" cmd /k "python run_frontend.py"

:: Open Browser
timeout /t 2
start http://localhost:3000

echo System Started! 
echo If the browser didn't open, visit http://localhost:3000 manually.
pause
