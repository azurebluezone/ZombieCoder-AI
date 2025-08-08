@echo off
echo ========================================
echo Starting ZombieCoder Background Services
echo ========================================

REM Change to the project directory
cd /d "%~dp0.."

REM Start Backend Server (Python) in background
echo Starting Backend Server (Port 5000)...
start "ZombieCoder Backend" /min python run.py

REM Wait a moment for backend to start
timeout /t 5 /nobreak >nul

REM Start Frontend Server (Next.js) in background
echo Starting Frontend Server (Port 3000)...
cd admin
start "ZombieCoder Frontend" /min npm run dev
cd ..

REM Wait a moment for frontend to start
timeout /t 5 /nobreak >nul

REM Start Voice Server (if needed) in background
echo Starting Voice Server (Port 5001)...
start "ZombieCoder Voice" /min python server/voice-server/app.py

echo ========================================
echo All services started in background!
echo ========================================
echo.
echo Services running:
echo - Backend API: http://localhost:5000
echo - Frontend Admin: http://localhost:3000
echo - Voice Server: http://localhost:5001
echo.
echo You can now work from any folder!
echo Press any key to exit this window...
pause >nul 