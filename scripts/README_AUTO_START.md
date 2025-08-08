# ZombieCoder Auto-Start & Global Integration

## 🎯 **আপনার লক্ষ্য অর্জিত!**

✅ **PC চালু হলেই** → সব সার্ভার Auto-start  
✅ **যেকোনো ফোল্ডারে** → লোকাল এজেন্ট ব্যবহার  
✅ **স্বাভাবিকভাবে** → কোন extra টাইপ না করে  
✅ **100% লোকাল** → কোন cloud API না  

---

## 🚀 **Quick Setup (একবারই করতে হবে):**

### **Step 1: Auto-Start Setup**
```bash
# Windows startup এ add করবে
scripts\setup-windows-startup.bat
```

### **Step 2: Global Integration**
```bash
# Desktop shortcuts এবং global access
scripts\global-editor-integration.bat
```

### **Step 3: Test Auto-Start**
```bash
# এখনই test করি
scripts\auto-start-services.bat
```

---

## 🎉 **এখন কীভাবে ব্যবহার করবেন:**

### **Method 1: Desktop Shortcuts (সবচেয়ে সহজ)**
- **"Start ZombieCoder Services"** → সব সার্ভার চালু
- **"ZombieCoder Control Panel"** → Monitor এবং control
- **"VS Code with ZombieCoder"** → VS Code extension সহ

### **Method 2: Auto-Start (সবচেয়ে স্বাভাবিক)**
- PC restart করলেই সব service চালু হবে
- কোন manual setup লাগবে না
- স্বাভাবিকভাবে editor ব্যবহার করবেন

### **Method 3: From Any Folder**
```bash
# যেকোনো folder থেকে
zombiecoder-cli.py status
zombiecoder-cli.py start
zombiecoder-cli.py agents
```

---

## 🤖 **Editor Integration:**

### **VS Code:**
- Desktop shortcut: **"VS Code with ZombieCoder"**
- Shortcuts: `Ctrl+Shift+Z` (chat), `Ctrl+Shift+R` (review)
- Right-click: Explain/Fix code

### **Cursor Editor:**
- Already configured with proxy
- Use normally - automatically uses local agents
- No extra setup needed

### **Any Other Editor:**
- Use REST Client extension
- File: `scripts/rest-client/zombiecoder-api.http`
- Direct API calls to local agents

---

## 📋 **Services Running:**

| Service | Port | Purpose |
|---------|------|---------|
| **Backend API** | 5000 | Main ZombieCoder server |
| **Frontend Admin** | 3000 | Web admin panel |
| **Cursor Proxy** | 11434 | Cursor Editor integration |

---

## 🔧 **Configuration Files:**

### **Cursor Config** (`~/.cursor/config.json`):
```json
{
  "customOpenAiApiKey": "sk-local-dummy-key",
  "customOpenAiApiBaseUrl": "http://localhost:11434/v1",
  "customOpenAiApiOrganization": "zombiecoder",
  "customOpenAiApiProject": "local-agents"
}
```

### **VS Code Extension** (`scripts/vscode-extension/`):
- Custom extension for local agent integration
- Keyboard shortcuts and context menus
- Direct communication with local API

---

## 🌟 **Benefits:**

✅ **Complete Privacy** - No data leaves your machine  
✅ **No API Limits** - Unlimited usage  
✅ **No Latency** - Instant responses  
✅ **No Costs** - Completely free  
✅ **Auto-Start** - No manual setup needed  
✅ **Global Access** - Work from any folder  
✅ **Smart Agents** - Automatic agent selection  

---

## 🚨 **Troubleshooting:**

### **Services Not Starting:**
```bash
# Check if ports are available
netstat -ano | findstr :5000
netstat -ano | findstr :11434

# Kill conflicting processes
taskkill /F /PID <PID_NUMBER>
```

### **Editor Not Using Local Agents:**
1. **Check if services are running:**
   ```bash
   python scripts\zombiecoder-cli.py status
   ```

2. **Restart services:**
   ```bash
   scripts\auto-start-services.bat
   ```

3. **Check Cursor config:**
   ```bash
   python scripts\zombiecoder-cli.py cursor-config
   ```

### **Auto-Start Not Working:**
1. **Check startup folder:**
   ```
   %APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
   ```

2. **Re-run setup:**
   ```bash
   scripts\setup-windows-startup.bat
   ```

---

## 📞 **Support:**

### **Quick Commands:**
```bash
# Check everything
python scripts\zombiecoder-cli.py status

# Start all services
scripts\auto-start-services.bat

# Open control panel
python scripts\system-tray-tool.py

# Test local agents
python scripts\zombiecoder-cli.py chat assistant "Hello!"
```

### **Manual Start (if needed):**
```bash
# Backend server
python run.py

# Frontend server
cd admin && npm run dev

# Cursor proxy
cd scripts\cursor-proxy && python proxy_server.py
```

---

## 🎯 **Usage Examples:**

### **VS Code:**
1. Click **"VS Code with ZombieCoder"** shortcut
2. Open any code file
3. Press `Ctrl+Shift+Z` → Chat with local agent
4. Press `Ctrl+Shift+R` → Code review
5. Right-click selected code → Explain/Fix

### **Cursor Editor:**
1. Open Cursor Editor
2. Use normally - it automatically uses local agents
3. No extra setup needed

### **Any Folder:**
1. Open Command Prompt
2. Type: `zombiecoder-cli.py status`
3. Type: `zombiecoder-cli.py chat assistant "Help me with Python"`

---

## 🌟 **Success Indicators:**

✅ **PC boot** → All services start automatically  
✅ **Any editor** → Uses local agents  
✅ **Any folder** → Access to local agents  
✅ **No cloud** → 100% local processing  
✅ **No limits** → Unlimited usage  
✅ **No latency** → Instant responses  

---

**🎉 এখন আপনি সম্পূর্ণ স্বাধীনভাবে AI assistance ব্যবহার করতে পারবেন!**

কোনো সমস্যা বা customization লাগলে জানাবেন। 