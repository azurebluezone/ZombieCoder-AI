# 🛠️ ZombieCoder Troubleshooting Guide

## 📍 সমস্যা সমাধান গাইড

### 🚨 **সাধারণ সমস্যা এবং সমাধান**

#### ❌ **1. Server Connection Error:**
```
Error: Failed to connect to ZombieCoder server: AggregateError
```

**সমাধান:**
```bash
# 1. সার্ভার স্টার্ট করুন
python server/main_server.py

# 2. অথবা batch file ব্যবহার করুন
scripts/start_server.bat

# 3. পোর্ট চেক করুন
netstat -ano | findstr :5000
```

#### ❌ **2. Girlfriend GPT Optimization Error:**
```
Error: Girlfriend GPT documentation optimization failed
```

**সমাধান:**
```bash
# 1. কনফিগারেশন ফিক্স করুন
python scripts/fix_connection_errors.py

# 2. এজেন্ট কনফিগারেশন আপডেট করুন
python scripts/update_agent_name.py "ZombieCoder AI (Local)"
```

#### ❌ **3. Agent Name Not Updating:**
```
Error: Agent name not reflecting in responses
```

**সমাধান:**
```bash
# 1. কনফিগারেশন ফাইল চেক করুন
cat server/ai/agents/config/agent_config.json

# 2. সার্ভার রিস্টার্ট করুন
python server/main_server.py restart

# 3. ডকুমেন্টেশন আপডেট করুন
python scripts/update_agent_name.py "আপনার নাম"
```

### 🔧 **System Status Check**

#### 📊 **Health Check Commands:**
```bash
# Server status
Invoke-WebRequest -Uri "http://localhost:5000/api/health" -Method GET

# Agent status
Invoke-WebRequest -Uri "http://localhost:5000/api/agents" -Method GET

# Girlfriend GPT test
Invoke-WebRequest -Uri "http://localhost:5000/api/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"message":"@him হ্যালো"}'
```

#### 🔍 **Configuration Check:**
```bash
# Check agent config
Get-Content server/ai/agents/config/agent_config.json

# Check Girlfriend GPT config
Get-Content server/ai/agents/girlfriend_gpt/config.yaml

# Check registry
Get-Content server/ai/agents/registry.yaml
```

### 🚀 **Quick Fix Scripts**

#### 🔧 **1. Connection Fix Script:**
```bash
python scripts/fix_connection_errors.py
```

#### 🔧 **2. Agent Name Update Script:**
```bash
python scripts/update_agent_name.py "ZombieCoder AI (Local)"
```

#### 🔧 **3. Server Start Script:**
```bash
scripts/start_server.bat
```

### 📋 **Step-by-Step Resolution**

#### ✅ **Step 1: Server Issues**
1. **Check if server is running:**
   ```bash
   netstat -ano | findstr :5000
   ```

2. **Start server if not running:**
   ```bash
   python server/main_server.py
   ```

3. **Check server logs:**
   ```bash
   Get-Content logs/server.log -Tail 20
   ```

#### ✅ **Step 2: Agent Configuration**
1. **Update agent name:**
   ```bash
   python scripts/update_agent_name.py "ZombieCoder AI (Local)"
   ```

2. **Fix Girlfriend GPT config:**
   ```bash
   python scripts/fix_connection_errors.py
   ```

3. **Test agent response:**
   ```bash
   Invoke-WebRequest -Uri "http://localhost:5000/api/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"message":"@him হ্যালো"}'
   ```

#### ✅ **Step 3: Optimization Issues**
1. **Enable optimization:**
   ```json
   {
     "optimization_enabled": true,
     "error_handling": true,
     "fallback_enabled": true
   }
   ```

2. **Update error handling:**
   ```json
   {
     "retry_attempts": 3,
     "timeout": 30,
     "fallback_strategy": "automatic"
   }
   ```

### 🎯 **Common Error Messages**

#### ❌ **"Failed to connect to ZombieCoder server"**
**Cause:** Server not running or port blocked
**Solution:** Start server with `python server/main_server.py`

#### ❌ **"Girlfriend GPT optimization failed"**
**Cause:** Configuration file issues
**Solution:** Run `python scripts/fix_connection_errors.py`

#### ❌ **"Agent name not updating"**
**Cause:** Cache or configuration sync issues
**Solution:** Restart server and update config

#### ❌ **"Documentation optimization error"**
**Cause:** File permission or path issues
**Solution:** Check file paths and permissions

### 📊 **Performance Monitoring**

#### ⚡ **Response Time Check:**
```bash
# Measure response time
$start = Get-Date
Invoke-WebRequest -Uri "http://localhost:5000/api/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"message":"@him হ্যালো"}'
$end = Get-Date
Write-Host "Response time: $(($end - $start).TotalMilliseconds)ms"
```

#### 🔍 **Memory Usage Check:**
```bash
# Check Python process memory
Get-Process python | Select-Object ProcessName, WorkingSet
```

### 🛠️ **Advanced Troubleshooting**

#### 🔧 **1. Port Conflicts:**
```bash
# Check what's using port 5000
netstat -ano | findstr :5000

# Kill process if needed
taskkill /F /PID <PID_NUMBER>
```

#### 🔧 **2. Python Dependencies:**
```bash
# Install required packages
pip install flask requests pyyaml

# Check installed packages
pip list
```

#### 🔧 **3. File Permissions:**
```bash
# Check file permissions
Get-Acl server/ai/agents/config/agent_config.json

# Fix permissions if needed
icacls server/ai/agents/config/agent_config.json /grant Everyone:F
```

### 🎉 **Success Indicators**

#### ✅ **System Working Properly:**
- Server responds to health check
- Girlfriend GPT responds to @him command
- Agent name shows correctly
- No error messages in logs
- Response time < 100ms

#### ✅ **Configuration Correct:**
- Agent name: "ZombieCoder AI (Local)"
- Server running on port 5000
- All config files present
- Fallback providers active

### 📝 **Log Files Location**

#### 📁 **Important Log Files:**
- `logs/server.log` - Server logs
- `logs/agent.log` - Agent logs
- `logs/error.log` - Error logs

#### 🔍 **Check Logs:**
```bash
# View recent server logs
Get-Content logs/server.log -Tail 50

# View error logs
Get-Content logs/error.log -Tail 20
```

---

**📝 Note:** এই গাইড অনুসরণ করে আপনার সমস্যা সমাধান হবে। যদি সমস্যা চলতে থাকে, তাহলে লগ ফাইল চেক করুন।
