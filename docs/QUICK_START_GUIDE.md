# 🚀 ZombieCoder AI - Quick Start Guide for Windows

## 📦 What You'll Get

### Server Package (`zombiecoder-ai-server.zip`)

- **Complete AI Server** with all features
- **Bengali Voice System** with TTS & STT
- **25 AI Agents** for different tasks
- **Video Generation** capabilities
- **Image Generation** with AI
- **Database** with sample data
- **Auto-installation** scripts

### Admin Package (`zombiecoder-ai-admin.zip`)

- **Modern Admin Panel** built with Next.js
- **Dashboard** with analytics
- **User Management** system
- **Agent Configuration** tools
- **Backup & Restore** features
- **Real-time Monitoring**

## ⚡ 5-Minute Setup

### Step 1: Install Prerequisites (2 minutes)

1. **Python 3.8+**: Download from <https://www.python.org/downloads/>
   - ✅ Check "Add Python to PATH" during installation
2. **Node.js 18+**: Download from <https://nodejs.org/>
   - ✅ Use default installation settings
3. **Git**: Download from <https://git-scm.com/>
   - ✅ Use default installation settings

### Step 2: Extract & Install (2 minutes)

1. **Extract Server Package**:

   ```cmd
   # Extract to C:\zombiecoder-ai\server\
   ```

2. **Extract Admin Package**:

   ```cmd
   # Extract to C:\zombiecoder-ai\admin\
   ```

### Step 3: Run Installation (1 minute)

1. **Install Server**:

   ```cmd
   cd C:\zombiecoder-ai\server
   install_windows.bat
   ```

2. **Install Admin**:

   ```cmd
   cd C:\zombiecoder-ai\admin
   install_windows.bat
   ```

## 🎯 Start the System

### Start Server First

```cmd
cd C:\zombiecoder-ai\server
start_server.bat
```

**Wait for 3 windows to open** (Main Server, Voice Server, Personal Agent)

### Start Admin Panel

```cmd
cd C:\zombiecoder-ai\admin
start_admin.bat
```

## 🌐 Access Your System

| Service | URL | Description |
|---------|-----|-------------|
| **Main Server** | <http://localhost:5000> | AI Chat & Core Features |
| **Voice Server** | <http://localhost:5001> | Bengali Voice Processing |
| **Personal Agent** | <http://localhost:5002> | Personal AI Assistant |
| **Admin Panel** | <http://localhost:3000> | System Administration |

## 🔑 Default Login

- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@zombiecoder.ai`

## 🎮 Quick Test

### Test AI Chat

1. Go to <http://localhost:5000>
2. Type: "Hello, how are you?"
3. Get instant AI response in Bengali!

### Test Voice

1. Go to <http://localhost:5001>
2. Click "Test Voice"
3. Hear AI speaking in Bengali!

### Test Admin Panel

1. Go to <http://localhost:3000>
2. Login with admin/admin123
3. Explore dashboard and features!

## 📋 What's Included

### 🤖 AI Agents (25 Total)

- **Personal Assistant** - Daily tasks & help
- **Code Helper** - Programming assistance
- **Creative Writer** - Content generation
- **Business Advisor** - Business guidance
- **Health Assistant** - Health information
- **And 20 more specialized agents...**

### 🎤 Voice Features

- **Text-to-Speech** in Bengali
- **Speech-to-Text** in Bengali
- **Voice Commands** support
- **Audio Processing** tools

### 🎬 Video Generation

- **AI Video Creation** from text
- **Video Editing** tools
- **Animation** generation
- **Template System**

### 🖼️ Image Generation

- **AI Image Creation** from prompts
- **Image Editing** capabilities
- **Style Transfer** features
- **Batch Processing**

### 🛒 E-commerce System

- **Product Catalog** management
- **Order Processing** system
- **Payment Integration** ready
- **Inventory Management**

### 📱 Mobile App Ready

- **API Endpoints** for mobile
- **Cross-platform** support
- **Push Notifications** ready
- **Offline Capabilities**

### 📊 Analytics Dashboard

- **Real-time Monitoring**
- **Usage Statistics**
- **Performance Metrics**
- **User Analytics**

## 🔧 Configuration

### Environment Variables

Create `.env` file in server directory:

```env
PORT=5000
DEBUG=True
VOICE_ENABLED=True
OPENAI_API_KEY=your_api_key_here
```

### Database

- **Location**: `server/database/zombiecoder_ai.db`
- **Type**: SQLite (no setup required)
- **Auto-created**: During installation
- **Sample Data**: Included by default

## 🆘 Troubleshooting

### Common Issues & Solutions

#### ❌ "Python not found"

**Solution**: Restart Command Prompt after Python installation

#### ❌ "Node.js not found"

**Solution**: Check PATH environment variable

#### ❌ "Port already in use"

**Solution**: Close other applications using ports 3000, 5000, 5001, 5002

#### ❌ "Permission denied"

**Solution**: Run Command Prompt as Administrator

#### ❌ "Module not found"

**Solution**: Re-run `install_windows.bat`

### Performance Tips

- **Use SSD** for better performance
- **16GB RAM** recommended
- **Close unnecessary** applications
- **Regular cleanup** of cache files

## 📞 Support

### Log Files

- **Server logs**: `server/logs/`
- **Admin logs**: `admin/.next/`

### Health Check

- **Server**: <http://localhost:5000/health>
- **Voice**: <http://localhost:5001/test>
- **Admin**: <http://localhost:3000>

### Getting Help

1. Check log files for errors
2. Verify all prerequisites installed
3. Ensure network connectivity
4. Check Windows Event Viewer

## 🔄 Updates

### Updating System

1. Stop all servers
2. Backup your data
3. Replace files with new versions
4. Re-run installation scripts
5. Restart servers

### Data Backup

Important directories:

- `server/database/`
- `server/storage/`
- `server/voice_cache/`
- `admin/.next/`

---

## 🎉 You're Ready

Your ZombieCoder AI system is now running with:

- ✅ 25 AI Agents ready to help
- ✅ Bengali voice system active
- ✅ Video & image generation working
- ✅ Admin panel for management
- ✅ Database with sample data
- ✅ All features operational

**Start exploring at <http://localhost:3000>!**

---

*Need help? Check the full documentation in `README_WINDOWS_INSTALLATION.md`*
