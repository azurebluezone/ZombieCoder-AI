# ⚡ দ্রুত কমান্ড রেফারেন্স

## 🚀 সার্ভার চালু করার কমান্ডগুলো:

### সব সার্ভার একসাথে:
```bash
scripts/start-all_servers.bat
```

### শুধু মেইন সার্ভার:
```bash
scripts/start-zombiecoder-server.bat
```

### অটো-স্টার্ট:
```bash
scripts/auto-start-services.bat
```

### Cursor Proxy:
```bash
scripts/cursor-proxy/start-proxy.bat
```

## 📊 স্ট্যাটাস চেক:

### সার্ভার স্ট্যাটাস:
```bash
python scripts/zombiecoder-cli.py status
```

### এজেন্ট লিস্ট:
```bash
python scripts/zombiecoder-cli.py agents
```

### API টেস্ট:
```bash
curl http://localhost:5000/health
```

## 💬 AI চ্যাট:

### CLI থেকে চ্যাট:
```bash
python scripts/zombiecoder-cli.py chat code_generator "আপনার প্রশ্ন এখানে"
```

### API থেকে চ্যাট:
```bash
Invoke-WebRequest -Uri "http://localhost:5000/api/vscode/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"agent": "code_generator", "message": "আপনার প্রশ্ন"}'
```

## 🔧 ট্রাবলশুটিং:

### পোর্ট চেক:
```bash
netstat -an | findstr ":5000"
```

### প্রসেস বন্ধ:
```bash
taskkill /f /im python.exe
```

### Cursor কনফিগ:
```bash
copy scripts\cursor-proxy\cursor-config.json %USERPROFILE%\.cursor\config.json
```

## 🎯 এডিটর ব্যবহার:

### Cursor Editor:
1. Cursor খুলুন
2. `Ctrl+K` চেপে AI চ্যাট করুন

### VS Code (যখন ইনস্টল করা থাকবে):
1. `Ctrl+Shift+P` চেপে Command Palette খুলুন
2. "ZombieCoder" টাইপ করুন

## 📍 গুরুত্বপূর্ণ URL:

- **মেইন সার্ভার**: http://localhost:5000
- **Cursor Proxy**: http://localhost:11434
- **হেলথ চেক**: http://localhost:5000/health
- **এজেন্ট লিস্ট**: http://localhost:5000/api/vscode/agents

## ✅ স্ট্যাটাস:

- ✅ Backend API: Running
- ✅ Cursor Proxy: Running
- ✅ MCP Models: Available
- ✅ AI Agents: 9 available
- ✅ Editor Integration: Active

---
**সর্বশেষ আপডেট**: $(Get-Date)
**সিস্টেম**: ✅ চালু
