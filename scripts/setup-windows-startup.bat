@echo off
echo ========================================
echo Setting up ZombieCoder Auto-Start
echo ========================================

REM Get current directory
set "PROJECT_DIR=%~dp0.."
set "STARTUP_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"

echo Project Directory: %PROJECT_DIR%
echo Startup Directory: %STARTUP_DIR%

REM Create shortcut for auto-start services
echo Creating startup shortcut...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%STARTUP_DIR%\ZombieCoder Auto-Start.lnk'); $Shortcut.TargetPath = 'cmd'; $Shortcut.Arguments = '/k \"cd /d \"%PROJECT_DIR%\" && scripts\auto-start-services.bat\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'cmd.exe'; $Shortcut.Save()"

if %ERRORLEVEL% EQU 0 (
    echo ✅ Auto-start shortcut created successfully!
    echo 📁 Location: %STARTUP_DIR%\ZombieCoder Auto-Start.lnk
    echo.
    echo 🎉 ZombieCoder will now start automatically when you boot your PC!
    echo.
    echo Next time you restart your computer:
    echo - All services will start automatically
    echo - You can use any editor with local agents
    echo - No manual setup required
) else (
    echo ❌ Failed to create auto-start shortcut
    echo 💡 Manual setup required
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To test auto-start now:
echo 1. Run: scripts\auto-start-services.bat
echo 2. Check if all services are running
echo 3. Use any editor with local agents
echo.
pause 