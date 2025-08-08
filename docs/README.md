# 🚀 ZombieCoder AI - Smart Management System

## Overview

ZombieCoder AI is a comprehensive AI management platform that provides intelligent automation, local AI model management, and a complete admin interface. The system includes a smart launcher that automatically handles port conflicts, dependency installation, and system setup.

## 🎯 Key Features

### 🤖 AI Management
- **Multi-Provider Support**: OpenAI, Anthropic, local models
- **Agent Management**: Create and manage AI agents
- **Voice Processing**: TTS/STT with Bengali support
- **Local AI Models**: Offline AI processing capabilities

### 🛠️ Smart Launcher
- **Auto-Port Management**: Resolves port conflicts automatically
- **Dependency Installation**: Installs missing packages
- **File Structure Creation**: Sets up necessary directories
- **Database Initialization**: Creates and configures databases
- **Service Monitoring**: Auto-restart failed services

### 📊 Admin Dashboard
- **User Management**: Complete user administration
- **System Monitoring**: Real-time system status
- **Backup Management**: Automated backup system
- **Log Management**: Comprehensive logging system

## 🚀 Quick Start

### Windows
```bash
# Double-click to start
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

## 📋 System Requirements

### Prerequisites
- **Python 3.8+**: [Download Python](https://python.org/)
- **Node.js 16+**: [Download Node.js](https://nodejs.org/)
- **Git**: [Download Git](https://git-scm.com/)

### Optional
- **MySQL**: For advanced database features
- **Local AI Models**: For offline processing

## 🏗️ Architecture

```
zombiecoder-ai/
├── run.py                 # Smart launcher
├── start-system.bat       # Windows launcher
├── test-system.py         # System test script
├── .env                   # Environment config
├── data/                  # Database and data
├── logs/                  # System logs
├── models/                # Local AI models
├── server/                # Python backend
│   ├── simple_app.py     # Flask server
│   └── requirements.txt  # Python deps
├── admin/                 # Next.js frontend
│   ├── package.json      # Node.js deps
│   └── app/              # Admin panel
└── backups/              # System backups
```

## 🔧 Configuration

### Environment Variables (.env)
```env
# Server Configuration
PORT=3000
API_PORT=5000
VOICE_PORT=5001

# Database
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:./data/ai_management.db

# API Keys
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here

# Local AI Models
LOCAL_LLM_ENABLED=true
LOCAL_TTS_ENABLED=true
LOCAL_STT_ENABLED=true
```

## 🌐 API Endpoints

### Main Server (Port 5000)
- `GET /` - Server information
- `GET /health` - Health check
- `GET /dashboard` - Simple dashboard
- `GET /api/users` - User management
- `GET /api/agents` - Agent management
- `GET /api/providers` - Provider management
- `GET /api/logs` - System logs

### Admin Panel (Port 3000)
- `http://localhost:3000` - Admin dashboard
- Complete web interface for system management

## 🧪 Testing

### Run System Tests
```bash
# Windows
test-system.bat

# Linux/Mac
python test-system.py
```

### Manual Testing
```bash
# Test main server
curl http://localhost:5000/health

# Test admin panel
curl http://localhost:3000

# Test database
python -c "import sqlite3; conn = sqlite3.connect('data/ai_management.db'); print('OK')"
```

## 🔍 Troubleshooting

### Common Issues

#### Port Already in Use
The smart launcher automatically resolves port conflicts:
```
⚠️ WARNING: Port 5000 is in use
✅ SUCCESS: Process killed, port freed
```

#### Missing Dependencies
The launcher installs missing packages automatically:
```
⚠️ WARNING: Missing package: flask
✅ SUCCESS: Dependencies installed
```

#### Database Issues
The system creates a new database if needed:
```
✅ SUCCESS: Database initialized
```

### Manual Fixes

#### Reset System
```bash
# Remove generated files
rm -rf data/ai_management.db logs/ .env

# Restart launcher
python run.py
```

#### Check Logs
```bash
# View launcher logs
tail -f logs/launcher.log

# View server logs
tail -f logs/simple_app.log
```

## 📚 Documentation

- [Smart Launcher Guide](README_LAUNCHER.md) - Detailed launcher documentation
- [API Documentation](docs/API.md) - Complete API reference
- [Admin Panel Guide](docs/ADMIN.md) - Admin interface guide
- [Local AI Models](docs/MODELS.md) - Local model management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Getting Help
1. Check the [troubleshooting guide](#troubleshooting)
2. Review the [documentation](#documentation)
3. Check system requirements
4. Verify network connectivity

### Reporting Issues
When reporting issues, include:
- Operating system and version
- Python and Node.js versions
- Error messages from logs
- Steps to reproduce

---

**Happy Coding! 🚀🤖**

*Built with ❤️ by the ZombieCoder AI Team* 