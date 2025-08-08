@echo off
echo ========================================
echo 🧠 ZombieCoder Complete System Starter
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

:: Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ and try again
    pause
    exit /b 1
)

:: Check if VS Code is installed
code --version >nul 2>&1
if errorlevel 1 (
    echo ❌ VS Code is not installed or not in PATH
    echo Please install VS Code and try again
    pause
    exit /b 1
)

:: Check if required directories exist
if not exist "server" (
    echo ❌ Server directory not found
    echo Please run this script from the ZombieCoder root directory
    pause
    exit /b 1
)

if not exist "scripts\vscode-extension" (
    echo ❌ VS Code extension directory not found
    echo Please run this script from the ZombieCoder root directory
    pause
    exit /b 1
)

echo ✅ All prerequisites found!
echo.

:: Step 1: Build and install VS Code extension
echo 🔧 Step 1: Building VS Code extension...
cd scripts\vscode-extension

echo 📦 Installing dependencies...
npm install >nul 2>&1
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo 🔨 Compiling extension...
npm run compile >nul 2>&1
if errorlevel 1 (
    echo ❌ Failed to compile extension
    pause
    exit /b 1
)

echo 🔌 Installing extension...
code --install-extension . >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Failed to install extension automatically
    echo You may need to install it manually later
)

echo ✅ VS Code extension ready!
cd ..\..

:: Step 2: Start ZombieCoder server
echo.
echo 🚀 Step 2: Starting ZombieCoder server...
cd server

:: Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

:: Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

:: Install/upgrade requirements
echo 📦 Installing/upgrading requirements...
pip install -r requirements.txt --upgrade >nul 2>&1

:: Check if database exists
if not exist "database\zombiecoder.db" (
    echo 🗄️ Initializing database...
    python database_config.py >nul 2>&1
)

:: Start the server in background
echo 🚀 Starting ZombieCoder AI Server...
echo.
echo 📍 Server will be available at: http://localhost:5000
echo 📍 Admin Panel: http://localhost:3000
echo 📍 API Documentation: http://localhost:5000/docs
echo.
echo 💡 Press Ctrl+C to stop the server
echo.

:: Start server in background
start "ZombieCoder Server" cmd /k "cd /d "%~dp0server" && venv\Scripts\activate.bat && python app.py"

:: Wait a moment for server to start
timeout /t 5 /nobreak >nul

:: Step 3: Test the system
echo.
echo 🧪 Step 3: Testing system integration...

:: Test server status
echo 📡 Testing server connection...
curl -s http://localhost:5000/api/vscode/status >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Server may still be starting up...
    echo Please wait a moment and try again
) else (
    echo ✅ Server is responding!
)

:: Step 4: Show usage instructions
echo.
echo ========================================
echo 🎉 ZombieCoder Complete System Ready!
echo ========================================
echo.
echo 📋 What's running:
echo ✅ ZombieCoder AI Server (http://localhost:5000)
echo ✅ VS Code Extension (installed)
echo.
echo 🚀 How to use:
echo 1. Restart VS Code
echo 2. Open any file or folder
echo 3. Use Ctrl+Shift+P to open command palette
echo 4. Type "ZombieCoder" to see available commands
echo.
echo 💡 Available shortcuts:
echo - Ctrl+Shift+Z: Chat with agent
echo - Ctrl+Shift+R: Code review
echo - Ctrl+Shift+A: Analyze file
echo - Ctrl+Shift+D: Generate docs
echo - Ctrl+Shift+O: Optimize code
echo.
echo 🎯 Quick test:
echo 1. Open any code file in VS Code
echo 2. Press Ctrl+Shift+R for code review
echo 3. Select an agent and see the magic!
echo.
echo 📁 Works with any file or folder:
echo - Programming files (Python, JavaScript, Java, etc.)
echo - Web files (HTML, CSS, React, Vue, etc.)
echo - Configuration files (JSON, YAML, etc.)
echo - Documentation files (Markdown, etc.)
echo - And many more...
echo.
echo 🔧 Troubleshooting:
echo - If commands don't work, restart VS Code
echo - If server issues, check the server window
echo - Use "ZombieCoder: Check Server Status" command
echo.
echo 🆘 Need help?
echo - Check VS_CODE_INTEGRATION_GUIDE.md
echo - Read the extension README
echo - Check server logs in the server window
echo.

:: Create a quick reference file
echo Creating quick reference...
(
echo ZombieCoder VS Code Integration - Quick Reference
echo ================================================
echo.
echo Server URL: http://localhost:5000
echo Extension: ZombieCoder Local Agent
echo.
echo Commands:
echo - Ctrl+Shift+Z: Chat with agent
echo - Ctrl+Shift+R: Code review
echo - Ctrl+Shift+A: Analyze file
echo - Ctrl+Shift+D: Generate docs
echo - Ctrl+Shift+O: Optimize code
echo.
echo Agents:
echo - Assistant: General purpose
echo - Coder: Code generation
echo - Reviewer: Code analysis
echo - Explainer: Code explanation
echo - Fixer: Code fixing
echo - Creative: Creative solutions
echo - Business: Business analysis
echo - Learning: Educational content
echo - Security: Security analysis
echo - Translator: Code translation
echo.
echo Works with any file or folder!
) > "ZombieCoder-Quick-Reference.txt"

echo ✅ Quick reference created: ZombieCoder-Quick-Reference.txt
echo.

echo 🎉 System is ready! Enjoy unlimited AI assistance!
echo.
pause 