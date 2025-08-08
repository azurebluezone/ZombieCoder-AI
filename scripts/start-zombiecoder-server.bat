@echo off
echo ========================================
echo 🚀 ZombieCoder AI Server Starter
echo ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

:: Check if required packages are installed
echo 📦 Checking dependencies...
python -c "import flask, mysql.connector, sqlite3" >nul 2>&1
if errorlevel 1 (
    echo ❌ Required packages are missing
    echo Installing required packages...
    pip install flask flask-cors mysql-connector-python python-dotenv
    if errorlevel 1 (
        echo ❌ Failed to install packages
        pause
        exit /b 1
    )
)

:: Create necessary directories
echo 📁 Creating directories...
if not exist "logs" mkdir logs
if not exist "data" mkdir data
if not exist "backups" mkdir backups

:: Check database connection
echo 🔍 Testing database connection...
python -c "from server.database_config import db_config; print('✅ Database connection test:', db_config.test_connection())"
if errorlevel 1 (
    echo ⚠️ Database connection failed, but continuing...
)

:: Check if server is already running
echo 🔍 Checking if server is already running...
netstat -an | findstr ":5000" >nul 2>&1
if not errorlevel 1 (
    echo ❌ Server is already running on port 5000
    echo Stopping existing server...
    taskkill /f /im python.exe >nul 2>&1
    timeout /t 2 /nobreak >nul
)

:: Start the server
echo 🚀 Starting ZombieCoder AI Server...
echo.
echo 📍 Server will be available at: http://localhost:5000
echo 📍 VS Code API endpoints: http://localhost:5000/api/vscode/*
echo 📍 Health check: http://localhost:5000/health
echo.
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0.."
python server/app.py

if errorlevel 1 (
    echo.
    echo ❌ Server failed to start
    echo.
    echo Troubleshooting:
    echo 1. Check if port 5000 is available
    echo 2. Ensure all dependencies are installed
    echo 3. Check database configuration
    echo 4. Review logs in server/logs/ directory
    echo.
    pause
    exit /b 1
) 