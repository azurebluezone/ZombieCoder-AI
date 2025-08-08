@echo off
echo ========================================
echo ZombieCoder AI Server - Windows Installer
echo ========================================
echo.

echo Installing Python dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo.
echo Installing additional packages...
python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
python -m pip install transformers datasets accelerate
python -m pip install openai-whisper
python -m pip install pydub
python -m pip install flask-cors
python -m pip install python-dotenv

echo.
echo Creating necessary directories...
if not exist "logs" mkdir logs
if not exist "storage" mkdir storage
if not exist "audio_outputs" mkdir audio_outputs
if not exist "voice_cache" mkdir voice_cache

echo.
echo Setting up environment...
echo PORT=5000 > .env
echo DEBUG=True >> .env
echo VOICE_ENABLED=True >> .env

echo.
echo Setting up database...
python setup_database.py

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo To start the server, run: start_server.bat
echo.
pause 