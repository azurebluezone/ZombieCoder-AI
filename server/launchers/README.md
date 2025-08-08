# 🚀 Smart Launcher Module

This module provides intelligent cross-platform launchers for Windows and Ubuntu, including:

## ✨ Features

### 🔍 **Smart System Check**
- Port availability verification
- File integrity validation
- Dependency verification
- Service status monitoring

### 🔧 **Auto-Recovery**
- Automatic dependency installation
- Missing file detection
- Local AI model integration for problem solving
- Self-healing capabilities

### 🚀 **One-Click Launch**
- Unified startup for all services
- Cross-platform compatibility
- Real-time status monitoring
- Graceful error handling

## 📁 Files

- `run.py` - Main smart launcher script
- `master_launcher.bat` - Windows launcher
- `master_launcher.sh` - Ubuntu launcher
- `env_setup.py` - Environment setup

## 🎯 Usage

### Windows
```bash
# Double-click or run:
server\launchers\master_launcher.bat

# Or directly:
python run.py
```

### Ubuntu/Linux
```bash
# Make executable and run:
chmod +x server/launchers/master_launcher.sh
./server/launchers/master_launcher.sh

# Or directly:
python3 run.py
```

## 🔧 What It Does

1. **System Check** - Verifies all requirements
2. **Auto-Fix** - Resolves issues automatically
3. **Database Setup** - Initializes SQLite database
4. **Service Launch** - Starts server and admin panel
5. **Monitoring** - Keeps services running

## 🌐 Access URLs

- **Main Server**: http://localhost:5000
- **Admin Panel**: http://localhost:3000
- **Database**: SQLite (zombiecoder_ai.db)

## 🤖 AI Integration

The launcher integrates with local AI models to:
- Diagnose issues automatically
- Suggest solutions
- Implement fixes
- Learn from previous problems

## 📊 Status Monitoring

Real-time monitoring of:
- ✅ Port availability
- ✅ File integrity
- ✅ Dependency status
- ✅ Service health
- ✅ Database connectivity