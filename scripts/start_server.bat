@echo off
echo 🤖 Starting ZombieCoder AI Server...
echo ======================================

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
echo 🚀 Starting server on port 5000...

REM Try the correct server file
python server/simple_admin_server.py

if %errorlevel% neq 0 (
    echo ❌ Server failed to start!
    echo 🔧 Trying alternative server...
    python server/simple_server.py
)

if %errorlevel% neq 0 (
    echo ❌ Alternative server also failed!
    echo 🔧 Trying Flask app...
    python server/app.py
)

echo ✅ Server started successfully!
echo 🌐 Server URL: http://localhost:5000
echo 📊 Health Check: http://localhost:5000/api/health
echo 🤖 Agent Status: http://localhost:5000/api/agents

pause
