# 🚀 ZombieCoder AI - Smart Launcher

## Overview

The ZombieCoder AI Smart Launcher is an intelligent system that automatically manages and launches the entire AI management platform. It handles port conflicts, dependency installation, file management, and local AI model management.

## Features

### 🔧 Automatic System Management
- **Port Conflict Resolution**: Automatically detects and resolves port conflicts
- **Dependency Management**: Installs missing Python and Node.js dependencies
- **File Structure Creation**: Creates necessary directories and files
- **Database Setup**: Initializes SQLite database with sample data
- **Local AI Model Management**: Manages local AI models for LLM, TTS, and STT

### 🛡️ Auto-Recovery System
- **Service Monitoring**: Continuously monitors running services
- **Auto-Restart**: Automatically restarts failed services
- **Error Handling**: Comprehensive error handling and logging
- **Graceful Shutdown**: Proper cleanup on system shutdown

### 🌐 Multi-Service Support
- **Main Server**: Flask-based API server (Port 5000)
- **Admin Panel**: Next.js admin interface (Port 3000)
- **Voice Server**: Voice processing server (Port 5001)
- **Database**: SQLite database with MySQL fallback

## Quick Start

### Windows
```bash
# Double-click the batch file
start-system.bat

# Or run from command line
python run.py
```

### Linux/Mac
```bash
# Make executable and run
chmod +x run.py
./run.py

# Or run with Python
python3 run.py
```

## System Requirements

### Prerequisites
- **Python 3.8+**: [Download Python](https://python.org/)
- **Node.js 16+**: [Download Node.js](https://nodejs.org/)
- **Git**: [Download Git](https://git-scm.com/)

### Optional
- **MySQL**: For advanced database features
- **Local AI Models**: For offline AI processing

## Directory Structure

```
zombiecoder-ai/
├── run.py                 # Main launcher script
├── start-system.bat       # Windows launcher
├── .env                   # Environment configuration
├── data/                  # Database and data files
│   └── ai_management.db   # SQLite database
├── logs/                  # System logs
├── models/                # Local AI models
│   ├── llm/              # Language models
│   ├── tts/              # Text-to-speech models
│   └── stt/              # Speech-to-text models
├── server/                # Python backend
│   ├── simple_app.py     # Simple Flask server
│   ├── requirements.txt  # Python dependencies
│   └── logs/             # Server logs
├── admin/                 # Next.js frontend
│   ├── package.json      # Node.js dependencies
│   └── app/              # Admin panel
└── backups/              # System backups
```

## Configuration

### Environment Variables (.env)
```env
# Server Configuration
PORT=3000
API_PORT=5000
VOICE_PORT=5001

# Database Configuration
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:./data/ai_management.db

# API Keys (add your keys here)
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Local AI Models
LOCAL_LLM_ENABLED=true
LOCAL_TTS_ENABLED=true
LOCAL_STT_ENABLED=true
```

## API Endpoints

### Main Server (Port 5000)
- `GET /` - Server information
- `GET /health` - Health check
- `GET /dashboard` - Simple dashboard
- `GET /api/users` - Get all users
- `GET /api/agents` - Get all agents
- `GET /api/providers` - Get all providers
- `GET /api/logs` - Get system logs
- `POST /api/test` - Test API
- `POST /api/log` - Add system log

### Admin Panel (Port 3000)
- `http://localhost:3000` - Admin dashboard
- User management
- Agent management
- Provider management
- System monitoring

## Local AI Models

### Supported Model Types
- **LLM (Language Models)**: llama, mistral, codellama, phi
- **TTS (Text-to-Speech)**: coqui, elevenlabs, local_tts
- **STT (Speech-to-Text)**: whisper, vosk, local_stt

### Model Directory Structure
```
models/
├── llm/
│   ├── llama/
│   ├── mistral/
│   └── codellama/
├── tts/
│   ├── coqui/
│   └── elevenlabs/
└── stt/
    ├── whisper/
    └── vosk/
```

## Troubleshooting

### Common Issues

#### Port Already in Use
The launcher automatically detects and resolves port conflicts. If you see:
```
⚠️ WARNING: Port 5000 (main_server) is in use
✅ SUCCESS: Successfully killed process on port 5000
```

#### Missing Dependencies
The launcher automatically installs missing dependencies:
```
⚠️ WARNING: Missing Python package: flask
✅ SUCCESS: Python dependencies installed successfully
```

#### Database Issues
If database setup fails, the launcher will create a new SQLite database:
```
✅ SUCCESS: Database setup completed
```

### Manual Troubleshooting

#### Check System Status
```bash
# Check if servers are running
curl http://localhost:5000/health
curl http://localhost:3000

# Check database
python -c "import sqlite3; conn = sqlite3.connect('data/ai_management.db'); print('Database OK')"
```

#### Restart Services
```bash
# Stop all services
Ctrl+C (in launcher terminal)

# Restart launcher
python run.py
```

#### Reset System
```bash
# Remove generated files
rm -rf data/ai_management.db
rm -rf logs/
rm -rf .env

# Restart launcher (will recreate everything)
python run.py
```

## Development

### Adding New Services
1. Add service configuration to `self.ports` in `SmartLauncher`
2. Create service startup method
3. Add service monitoring in main loop

### Adding New Dependencies
1. Add to `self.python_deps` or `self.node_deps`
2. Update requirements files
3. Test installation process

### Adding Local AI Models
1. Add model to `self.local_models`
2. Create model directory structure
3. Update model management logic

## Logging

### Log Files
- `logs/launcher.log` - Launcher system logs
- `logs/simple_app.log` - Server application logs
- `logs/admin.log` - Admin panel logs

### Log Levels
- **INFO**: General information
- **SUCCESS**: Successful operations
- **WARNING**: Non-critical issues
- **ERROR**: Critical errors
- **DEBUG**: Debug information

## Backup and Recovery

### Automatic Backups
The system creates automatic backups in the `backups/` directory:
- Database backups
- Configuration backups
- Log backups

### Manual Backup
```bash
# Create manual backup
python -c "import shutil; shutil.copy2('data/ai_management.db', 'backups/manual_backup.db')"
```

### Restore from Backup
```bash
# Restore database
cp backups/backup_file.db data/ai_management.db
```

## Security

### API Keys
- Store API keys in `.env` file
- Never commit API keys to version control
- Use environment variables in production

### Database Security
- SQLite database is local only
- Use MySQL with proper authentication for production
- Regular database backups

### Network Security
- Services run on localhost by default
- Configure firewall rules for production
- Use HTTPS in production

## Performance

### Optimization Tips
- Use local AI models for better performance
- Configure database connection pooling
- Monitor system resources
- Regular log cleanup

### Resource Requirements
- **Minimum**: 4GB RAM, 2 CPU cores
- **Recommended**: 8GB RAM, 4 CPU cores
- **Local AI Models**: Additional 4-8GB RAM per model

## Support

### Getting Help
1. Check the logs in `logs/` directory
2. Review this README
3. Check system requirements
4. Verify network connectivity

### Reporting Issues
When reporting issues, include:
- Operating system and version
- Python and Node.js versions
- Error messages from logs
- Steps to reproduce the issue

## License

This project is part of the ZombieCoder AI system. See the main project license for details.

---

**Happy Coding! 🚀🤖** 