@echo off
echo ========================================
echo ZombieCoder Auto-Start Services
echo ========================================

REM Change to project directory
cd /d "C:\zombiecoder"

echo.
echo 🚀 Starting ZombieCoder services...
echo.

REM Start Backend Server (Python)
echo Starting Backend Server (Port 5000)...
start "ZombieCoder Backend" /min python run.py

REM Wait for backend to start
timeout /t 10 /nobreak >nul

REM Start Frontend Server (Next.js)
echo Starting Frontend Server (Port 3000)...
cd admin
start "ZombieCoder Frontend" /min npm run dev
cd ..

REM Wait for frontend to start
timeout /t 10 /nobreak >nul

REM Start Cursor Proxy Server
echo Starting Cursor Proxy Server (Port 11434)...
cd scripts\cursor-proxy
start "ZombieCoder Cursor Proxy" /min python proxy_server.py
cd ..\..

REM Wait for proxy to start
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo ✅ All services started successfully!
echo ========================================
echo.
echo Services running:
echo - Backend API: http://localhost:5000
echo - Frontend Admin: http://localhost:3000
echo - Cursor Proxy: http://localhost:11434
echo.
echo You can now use any editor with local agents!
echo.
echo Press any key to exit...
pause >nul 