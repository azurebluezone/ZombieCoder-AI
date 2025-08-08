@echo off
echo ========================================
echo 🔌 ZombieCoder VS Code Extension Installer
echo ========================================
echo.

:: Check if VS Code is installed
code --version >nul 2>&1
if errorlevel 1 (
    echo ❌ VS Code is not installed or not in PATH
    echo Please install VS Code and try again
    echo Download from: https://code.visualstudio.com/
    pause
    exit /b 1
)

:: Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ and try again
    echo Download from: https://nodejs.org/
    pause
    exit /b 1
)

:: Check if npm is installed
npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ npm is not installed or not in PATH
    echo Please install npm and try again
    pause
    exit /b 1
)

:: Navigate to extension directory
if not exist "scripts\vscode-extension" (
    echo ❌ VS Code extension directory not found
    echo Please run this script from the ZombieCoder root directory
    pause
    exit /b 1
)

cd scripts\vscode-extension

:: Check if package.json exists
if not exist "package.json" (
    echo ❌ package.json not found in extension directory
    echo Please check the extension directory structure
    pause
    exit /b 1
)

:: Install dependencies
echo 📦 Installing extension dependencies...
npm install
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

:: Compile the extension
echo 🔧 Compiling extension...
npm run compile
if errorlevel 1 (
    echo ❌ Extension compilation failed
    echo Please check the TypeScript compilation errors
    pause
    exit /b 1
)

:: Check if compilation was successful
if not exist "out\extension.js" (
    echo ❌ Extension compilation failed - extension.js not found
    pause
    exit /b 1
)

:: Install the extension locally
echo 📦 Installing extension locally...
code --install-extension .
if errorlevel 1 (
    echo ❌ Failed to install extension
    echo Please try running VS Code as administrator
    pause
    exit /b 1
)

:: Test the extension
echo 🧪 Testing extension installation...
code --list-extensions | findstr "zombiecoder" >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Extension may not be properly installed
    echo Please restart VS Code and check the extensions panel
) else (
    echo ✅ Extension installed successfully!
)

:: Check if ZombieCoder server is running
echo 🔍 Checking ZombieCoder server status...
curl -s http://localhost:5000/api/vscode/status >nul 2>&1
if errorlevel 1 (
    echo ⚠️ ZombieCoder server is not running
    echo Please start the server using: scripts\start-zombiecoder-server.bat
) else (
    echo ✅ ZombieCoder server is running!
)

echo.
echo ========================================
echo 🎉 Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Restart VS Code
echo 2. Open Command Palette (Ctrl+Shift+P)
echo 3. Type "ZombieCoder" to see available commands
echo 4. Start ZombieCoder server if not running
echo.
echo Available commands:
echo - ZombieCoder: Chat with Local Agent (Ctrl+Shift+Z)
echo - ZombieCoder: Code Review (Ctrl+Shift+R)
echo - ZombieCoder: Analyze Current File (Ctrl+Shift+A)
echo - ZombieCoder: Generate Documentation (Ctrl+Shift+D)
echo - ZombieCoder: Optimize Code (Ctrl+Shift+O)
echo - ZombieCoder: Check Server Status
echo.
echo For help, visit: https://github.com/zombiecoder/vscode-extension
echo.
pause 