@echo off
echo 🎛️ Starting ZombieCoder Control Dashboard...
echo ================================================

cd /d "%~dp0.."

echo 📁 Current directory: %CD%
echo 🔧 Checking Python installation...

python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python first.
    pause
    exit /b 1
)

echo ✅ Python found
echo 🚀 Starting dashboard on port 5001...

python server/dashboard_server.py

if %errorlevel% neq 0 (
    echo ❌ Dashboard failed to start!
    echo 🔧 Please check if main server is running on port 5000
)

echo ✅ Dashboard started successfully!
echo 🌐 Dashboard URL: http://localhost:5001
echo 🔗 Main Server: http://localhost:5000
echo 📊 Real-time monitoring for 23+ providers and 13 agents

pause
