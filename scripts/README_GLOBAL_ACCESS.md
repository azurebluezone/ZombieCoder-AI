# ZombieCoder Global Access Tools

এই টুলগুলো আপনাকে যেকোনো ফোল্ডার থেকে ZombieCoder সার্ভার ও এজেন্টদের সাথে কাজ করতে সাহায্য করবে।

## 🚀 Quick Start

### ১. Desktop Shortcuts তৈরি করুন
```bash
# Desktop-এ shortcuts তৈরি করুন
scripts\create-desktop-shortcuts.bat
```

### ২. Background Services চালু করুন
```bash
# সব সার্ভার background-এ চালু করুন
scripts\start-background-services.bat
```

### ৩. System Tray Tool চালু করুন
```bash
# System tray থেকে control করুন
python scripts\system-tray-tool.py
```

## 📋 Available Tools

### ১. System Tray Tool (`system-tray-tool.py`)
- **GUI Interface** - সবকিছু একসাথে control করুন
- **Server Status** - কোন সার্ভার চলছে কিনা দেখুন
- **Quick Actions** - Admin panel, Chat, Services start/stop

### ২. CLI Tool (`zombiecoder-cli.py`)
- **Command Line Interface** - যেকোনো ফোল্ডার থেকে
- **Server Management** - status, start, stop
- **Agent Chat** - সরাসরি এজেন্টদের সাথে কথা বলুন

### ৩. Background Services (`start-background-services.bat`)
- **Auto Start** - সব সার্ভার background-এ চালু
- **No Terminal Blocking** - টার্মিনাল ব্লক হবে না
- **Persistent** - সার্ভারগুলো সবসময় চলবে

## 🛠️ Usage Examples

### System Tray Tool
```bash
# GUI tool চালু করুন
python scripts\system-tray-tool.py
```
**Features:**
- ✅ Server status monitoring
- 🚀 Start/stop services
- 🌐 Open admin panel
- 🤖 Chat with agents
- 📊 Real-time status

### CLI Tool
```bash
# Server status চেক করুন
python scripts\zombiecoder-cli.py status

# সব service চালু করুন
python scripts\zombiecoder-cli.py start

# Available agents দেখুন
python scripts\zombiecoder-cli.py agents

# এজেন্টের সাথে কথা বলুন
python scripts\zombiecoder-cli.py chat assistant "Hello, how are you?"

# Admin panel খুলুন
python scripts\zombiecoder-cli.py admin

# Help দেখুন
python scripts\zombiecoder-cli.py help
```

### Background Services
```bash
# সব service background-এ চালু করুন
scripts\start-background-services.bat
```

## 🌐 Service URLs

সার্ভারগুলো চালু হলে এই URL-গুলোতে access পাবেন:

- **Backend API:** http://localhost:5000
- **Admin Panel:** http://localhost:3000
- **Voice Server:** http://localhost:5001

## 📁 Desktop Shortcuts

Desktop shortcuts তৈরি করার পর:

1. **ZombieCoder System Tray** - GUI control panel
2. **ZombieCoder CLI** - Command line interface
3. **Start ZombieCoder Services** - Background services
4. **ZombieCoder Admin Panel** - Web interface

## 🔧 Configuration

### Environment Variables
সব configuration `.env` ফাইলে আছে:
```
NEXT_PUBLIC_API_URL=http://localhost:5000
PORT=3000
API_PORT=5000
VOICE_PORT=5001
```

### Customization
- **API URLs** পরিবর্তন করতে: `scripts/zombiecoder-cli.py` ও `scripts/system-tray-tool.py` এডিট করুন
- **Ports** পরিবর্তন করতে: `.env` ফাইল এডিট করুন
- **Services** যোগ করতে: `start-background-services.bat` এডিট করুন

## 🚨 Troubleshooting

### Services চালু হচ্ছে না?
```bash
# Port conflicts চেক করুন
netstat -ano | findstr :5000
netstat -ano | findstr :3000
netstat -ano | findstr :5001

# Process kill করুন (যদি দরকার হয়)
taskkill /F /PID <PID_NUMBER>
```

### CLI Tool কাজ করছে না?
```bash
# Python path চেক করুন
python --version

# Dependencies ইনস্টল করুন
pip install requests

# Script permissions চেক করুন
dir scripts\zombiecoder-cli.py
```

### System Tray Tool error?
```bash
# tkinter ইনস্টল করুন (যদি না থাকে)
pip install tk

# Python path চেক করুন
python -c "import tkinter; print('tkinter OK')"
```

## 📞 Support

কোনো সমস্যা হলে:
1. **Error message** কপি করে দিন
2. **Server status** চেক করুন
3. **Logs** দেখুন (`logs/` ফোল্ডারে)

## 🎯 Benefits

✅ **No Terminal Blocking** - সার্ভার চালু রেখে অন্য কাজ করুন  
✅ **Global Access** - যেকোনো ফোল্ডার থেকে access  
✅ **Easy Management** - GUI ও CLI দুটোই  
✅ **Persistent Services** - সার্ভারগুলো সবসময় চলবে  
✅ **Quick Actions** - Desktop shortcuts থেকে দ্রুত access  

---

**🎉 এখন আপনি যেকোনো ফোল্ডার থেকে ZombieCoder এজেন্টদের সাথে কাজ করতে পারবেন!** 