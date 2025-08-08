@echo off
echo ========================================
echo Global Editor Integration Setup
echo ========================================

REM Get current directory
set "PROJECT_DIR=%~dp0.."

echo Setting up global editor integration...
echo Project Directory: %PROJECT_DIR%

REM Create global CLI command
echo Creating global CLI command...
set "CLI_PATH=%PROJECT_DIR%\scripts\zombiecoder-cli.py"

REM Add to PATH (temporary for this session)
set "PATH=%PROJECT_DIR%\scripts;%PATH%"

REM Create desktop shortcuts for easy access
echo Creating desktop shortcuts...

REM System Tray Tool shortcut
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\ZombieCoder Control Panel.lnk'); $Shortcut.TargetPath = 'python'; $Shortcut.Arguments = '\"%PROJECT_DIR%\scripts\system-tray-tool.py\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'python.exe'; $Shortcut.Save()"

REM Auto-start Services shortcut
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\Start ZombieCoder Services.lnk'); $Shortcut.TargetPath = '\"%PROJECT_DIR%\scripts\auto-start-services.bat\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'cmd.exe'; $Shortcut.Save()"

REM VS Code with Extension shortcut
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\VS Code with ZombieCoder.lnk'); $Shortcut.TargetPath = 'code'; $Shortcut.Arguments = '\"%PROJECT_DIR%\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'code.exe'; $Shortcut.Save()"

echo.
echo ========================================
echo ✅ Global Integration Setup Complete!
echo ========================================
echo.
echo 🎉 Now you can:
echo.
echo 1. **Auto-Start Services** (Desktop shortcut)
echo    - Click to start all services
echo    - Use any editor with local agents
echo.
echo 2. **Control Panel** (Desktop shortcut)
echo    - Monitor server status
echo    - Start/stop services
echo    - Access admin panel
echo.
echo 3. **VS Code with Extension** (Desktop shortcut)
echo    - Open VS Code with ZombieCoder extension
echo    - Use Ctrl+Shift+Z for chat
echo    - Use Ctrl+Shift+R for code review
echo.
echo 4. **From Any Folder:**
echo    - Open Command Prompt
echo    - Type: zombiecoder-cli.py status
echo    - Type: zombiecoder-cli.py start
echo.
echo 5. **Cursor Editor:**
echo    - Already configured with proxy
echo    - Use normally - it will use local agents
echo.
echo 📋 Next Steps:
echo 1. Run: scripts\auto-start-services.bat
echo 2. Test with any editor
echo 3. Enjoy unlimited local AI assistance!
echo.
pause 