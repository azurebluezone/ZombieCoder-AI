@echo off
echo ========================================
echo Starting ZombieCoder AI Server
echo ========================================
echo.

echo Starting main server...
start "ZombieCoder AI Server" python app.py

echo.
echo Starting voice server...
start "Voice Server" python voice_server.py

echo.
echo Starting personal agent server...
start "Personal Agent Server" python personal_agent_server.py

echo.
echo ========================================
echo All servers started successfully!
echo ========================================
echo.
echo Main Server: http://localhost:5000
echo Voice Server: http://localhost:5001
echo Personal Agent: http://localhost:5002
echo.
echo Press any key to close this window...
pause > nul 