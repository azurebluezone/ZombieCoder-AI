@echo off
echo Creating ZombieCoder Desktop Shortcuts...
echo ========================================

REM Get the current directory (project root)
set "PROJECT_DIR=%~dp0.."
set "DESKTOP_DIR=%USERPROFILE%\Desktop"

echo Project Directory: %PROJECT_DIR%
echo Desktop Directory: %DESKTOP_DIR%

REM Create shortcut for System Tray Tool
echo Creating System Tray Tool shortcut...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP_DIR%\ZombieCoder System Tray.lnk'); $Shortcut.TargetPath = 'python'; $Shortcut.Arguments = '\"%PROJECT_DIR%\scripts\system-tray-tool.py\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'python.exe'; $Shortcut.Save()"

REM Create shortcut for CLI Tool
echo Creating CLI Tool shortcut...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP_DIR%\ZombieCoder CLI.lnk'); $Shortcut.TargetPath = 'cmd'; $Shortcut.Arguments = '/k \"cd /d \"%PROJECT_DIR%\" && python scripts\zombiecoder-cli.py help\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'cmd.exe'; $Shortcut.Save()"

REM Create shortcut for Start Services
echo Creating Start Services shortcut...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP_DIR%\Start ZombieCoder Services.lnk'); $Shortcut.TargetPath = '\"%PROJECT_DIR%\scripts\start-background-services.bat\"'; $Shortcut.WorkingDirectory = '%PROJECT_DIR%'; $Shortcut.IconLocation = 'cmd.exe'; $Shortcut.Save()"

REM Create shortcut for Admin Panel
echo Creating Admin Panel shortcut...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP_DIR%\ZombieCoder Admin Panel.lnk'); $Shortcut.TargetPath = 'http://localhost:3000'; $Shortcut.Save()"

echo.
echo ========================================
echo Shortcuts created successfully!
echo ========================================
echo.
echo Created shortcuts:
echo - ZombieCoder System Tray.lnk
echo - ZombieCoder CLI.lnk  
echo - Start ZombieCoder Services.lnk
echo - ZombieCoder Admin Panel.lnk
echo.
echo You can now access ZombieCoder from your desktop!
pause 