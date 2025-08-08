# ZombieCoder AI - Windows Installation Guide

## 📋 System Requirements

### Minimum Requirements

- **OS:** Windows 10/11 (64-bit)
- **RAM:** 8GB (16GB recommended)
- **Storage:** 10GB free space
- **Python:** 3.8 or higher
- **Node.js:** 18.0 or higher
- **Git:** Latest version

### Recommended Requirements

- **OS:** Windows 11 (64-bit)
- **RAM:** 16GB or higher
- **Storage:** 20GB free space
- **GPU:** NVIDIA GPU with 4GB+ VRAM (optional, for faster AI processing)

## 🚀 Quick Installation

### Step 1: Install Prerequisites

#### Install Python 3.8+

1. Download Python from: <https://www.python.org/downloads/>
2. During installation, **check "Add Python to PATH"**
3. Verify installation: `python --version`

#### Install Node.js 18+

1. Download Node.js from: <https://nodejs.org/>
2. Install with default settings
3. Verify installation: `node --version` and `npm --version`

#### Install Git

1. Download Git from: <https://git-scm.com/>
2. Install with default settings
3. Verify installation: `git --version`

#### Install XAMPP

1. Download XAMPP from: <https://www.apachefriends.org/>
2. Install with default settings
3. Start XAMPP Control Panel
4. Start MySQL service
5. Verify MySQL is running on port 3306 or 3307

### Step 2: Extract Packages

1. Extract `zombiecoder-ai-server.zip` to `C:\zombiecoder-ai\server\`
2. Extract `zombiecoder-ai-admin.zip` to `C:\zombiecoder-ai\admin\`

### Step 3: Install Server

1. Open Command Prompt as Administrator
2. Navigate to server directory:

   ```cmd
   cd C:\zombiecoder-ai\server
   ```

3. Copy XAMPP database files (optional):

   ```cmd
   copy_xampp_database.bat
   ```

4. Run installation:

   ```cmd
   install_windows.bat
   ```

### Step 4: Install Admin Panel

1. Open new Command Prompt as Administrator
2. Navigate to admin directory:

   ```cmd
   cd C:\zombiecoder-ai\admin
   ```

3. Run installation:

   ```cmd
   install_windows.bat
   ```

## 🎯 Starting the System

### Start Server (Required First)

1. Navigate to server directory:

   ```cmd
   cd C:\zombiecoder-ai\server
   ```

2. Run:

   ```cmd
   start_server.bat
   ```

3. Wait for all servers to start (3 separate windows)

### Start Admin Panel

1. Open new Command Prompt
2. Navigate to admin directory:

   ```cmd
   cd C:\zombiecoder-ai\admin
   ```

3. Run:

   ```cmd
   start_admin.bat
   ```

## 🌐 Access URLs

- **Main Server:** <http://localhost:5000>
- **Voice Server:** <http://localhost:5001>
- **Personal Agent:** <http://localhost:5002>
- **Admin Panel:** <http://localhost:3000>

## 📁 Directory Structure

```
C:\zombiecoder-ai\
├── server\                 # AI Server Package
│   ├── app.py             # Main server
│   ├── voice_server.py    # Voice processing
│   ├── personal_agent_server.py
│   ├── install_windows.bat
│   ├── start_server.bat
│   └── requirements.txt
│
└── admin\                 # Admin Panel Package
    ├── app\               # Next.js app
    ├── package.json
    ├── install_windows.bat
    └── start_admin.bat
```

## 🔧 Configuration

### Environment Variables (Server)

Create `.env` file in server directory:

```env
PORT=5000
DEBUG=True
VOICE_ENABLED=True
OPENAI_API_KEY=your_api_key_here
```

### Database Configuration

The system uses MySQL with XAMPP. Database configuration:

**Port 3306 (Default - No Password):**
- Host: 127.0.0.1
- Port: 3306
- Username: root
- Password: (empty)

**Port 3307 (Alternative - With Password):**
- Host: 127.0.0.1
- Port: 3307
- Username: root
- Password: 105585

**Database Files:**
- `server/database_backup/` - XAMPP database backup
- `server/voice_cache/` - Voice cache
- `server/storage/` - File storage

## 🛠️ Troubleshooting

### Common Issues

#### 1. Python not found

- Ensure Python is added to PATH
- Restart Command Prompt after Python installation

#### 2. Node.js not found

- Ensure Node.js is properly installed
- Check PATH environment variable

#### 3. Port already in use

- Close other applications using ports 3000, 5000, 5001, 5002
- Or change ports in configuration files

#### 4. Permission denied

- Run Command Prompt as Administrator
- Check Windows Defender/Firewall settings

#### 5. Module not found errors

- Re-run `install_windows.bat`
- Check internet connection during installation

### Performance Optimization

#### For Better Performance

1. **Increase RAM allocation:**
   - Edit `server/app.py`
   - Set `max_memory_usage` higher

2. **Use GPU acceleration:**
   - Install CUDA toolkit
   - Install PyTorch with CUDA support

3. **Optimize storage:**
   - Use SSD for better I/O performance
   - Regular cleanup of cache files

## 📞 Support

### Log Files Location

- Server logs: `server/logs/`
- Admin logs: `admin/.next/`

### Getting Help

1. Check log files for error messages
2. Ensure all prerequisites are installed
3. Verify network connectivity
4. Check Windows Event Viewer for system errors

## 🔄 Updates

### Updating the System

1. Stop all servers
2. Backup your data
3. Replace files with new versions
4. Re-run installation scripts
5. Restart servers

### Data Backup

Important directories to backup:

- `server/database/`
- `server/storage/`
- `server/voice_cache/`
- `admin/.next/`

## ✅ Verification

### Test System Health

1. **Server Test:** <http://localhost:5000/health>
2. **Voice Test:** <http://localhost:5001/test>
3. **Admin Test:** <http://localhost:3000>

### Expected Response

- All endpoints should return status 200
- No error messages in console
- All services running without issues

---

**Note:** This system requires internet connection for initial setup and AI model downloads. First run may take longer due to model downloads.
