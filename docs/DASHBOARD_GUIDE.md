# 🤖 ZombieCoder Control Dashboard Guide

## 📊 **Overview**

ZombieCoder Control Dashboard is a real-time monitoring system that tracks the status of **23+ AI providers** and **13 AI agents** with industry best practices.

## 🌐 **Dashboard URLs**

- **Dashboard Interface:** http://localhost:5001
- **API Health Check:** http://localhost:5001/api/health
- **Providers Status:** http://localhost:5001/api/providers
- **Agents Status:** http://localhost:5001/api/agents
- **Complete Status:** http://localhost:5001/api/status

## 🚀 **Quick Start**

### **1. Start Dashboard:**
```bash
# Method 1: Direct Python
python server/dashboard_server.py

# Method 2: Batch Script
scripts/start_dashboard.bat
```

### **2. Access Dashboard:**
Open your browser and go to: **http://localhost:5001**

## 📈 **Features**

### **Real-time Monitoring:**
- ✅ **23+ AI Providers** status with latency tracking
- ✅ **13 AI Agents** status with response time
- ✅ **Live Status Lights** (Green=Online, Red=Offline, Orange=Unknown)
- ✅ **Auto-refresh** every 5 seconds
- ✅ **Real-time logs** with timestamps

### **Provider Categories:**
- 🌐 **Cloud Providers:** OpenAI, HuggingFace, Together AI, Anthropic, Google AI, Azure, Cohere, Mistral AI, Perplexity, DeepSeek, Gemini, Claude, Replit
- 🏠 **Local Providers:** Local Models, Ollama, Llama, Falcon, Microsoft Phi, Google Gemma, Qwen, Code Llama, WizardCoder, StarCoder, Tabby

### **Agent Categories:**
- 💕 **Relationship:** Girlfriend GPT, Relationship Agent
- 🤖 **Assistant:** ZombieCoder AI (Local)
- 💻 **Development:** ProCoder
- ✍️ **Creative:** Creative Writer, Blog Writer BN
- 💼 **Business:** Business Agent
- 📚 **Education:** Learning Agent, Instruct Agent
- 📱 **Communication:** SMS Reply
- 🌍 **Language:** Translation Agent
- 📊 **Data:** DB Analyzer
- 🔒 **Security:** Security Agent

## 🎯 **Status Indicators**

### **Provider Status:**
- 🟢 **Online:** Provider is responding (latency shown)
- 🔴 **Offline:** Provider is not responding
- 🟡 **Unknown:** Status unclear

### **Agent Status:**
- 🟢 **Online:** Agent is responding (response time shown)
- 🔴 **Offline:** Agent is not responding
- 🟡 **Unknown:** Status unclear

## 📊 **Statistics Dashboard**

The dashboard shows:
- **Online Providers:** Number of working providers
- **Online Agents:** Number of working agents
- **Total Providers:** 23+ providers
- **Total Agents:** 13 agents

## 🔧 **API Endpoints**

### **Health Check:**
```bash
GET http://localhost:5001/api/health
```
Response:
```json
{
  "status": "healthy",
  "dashboard": "running",
  "timestamp": "2025-08-08T08:21:19.097800"
}
```

### **Providers Status:**
```bash
GET http://localhost:5001/api/providers
```
Response:
```json
{
  "local": {
    "name": "Local Models",
    "type": "local",
    "priority": 1,
    "status": "online",
    "latency": 50,
    "last_check": "2025-08-08T08:21:24.894139"
  },
  "openai": {
    "name": "OpenAI",
    "type": "cloud",
    "priority": 2,
    "status": "online",
    "latency": 200,
    "last_check": "2025-08-08T08:21:24.894139"
  }
  // ... more providers
}
```

### **Agents Status:**
```bash
GET http://localhost:5001/api/agents
```
Response:
```json
{
  "girlfriend_gpt": {
    "name": "Girlfriend GPT",
    "command": "@him",
    "category": "relationship",
    "status": "online",
    "response_time": 100,
    "last_check": "2025-08-08T08:22:18.838972"
  }
  // ... more agents
}
```

### **Complete Status:**
```bash
GET http://localhost:5001/api/status
```
Response includes all providers, agents, system health, and logs.

## 🛠️ **Troubleshooting**

### **Dashboard Not Starting:**
1. Check if main server is running on port 5000
2. Ensure Python is installed
3. Check for port conflicts

### **Providers Showing Offline:**
1. Check internet connection for cloud providers
2. Verify API keys are configured
3. Check local provider installations (Ollama, etc.)

### **Agents Showing Offline:**
1. Ensure main server is running
2. Check agent configurations
3. Verify database connection

## 📝 **Logs**

The dashboard shows real-time logs including:
- System health checks
- Provider status updates
- Agent response times
- Error messages
- Success confirmations

## 🔄 **Auto-refresh**

- Dashboard updates every **5 seconds**
- Status lights pulse to show activity
- Logs scroll automatically
- Statistics update in real-time

## 🎨 **UI Features**

- **Responsive Design:** Works on desktop and mobile
- **Modern UI:** Gradient backgrounds, smooth animations
- **Status Lights:** Animated pulse effect
- **Hover Effects:** Cards lift on hover
- **Dark Logs:** Terminal-style log display

## 🚀 **Performance**

- **Background Updates:** Status checks every 30 seconds
- **Non-blocking:** UI remains responsive during updates
- **Error Handling:** Graceful degradation on failures
- **Memory Efficient:** Only keeps last 10 logs in memory

## 📋 **Commands**

### **Start Dashboard:**
```bash
python server/dashboard_server.py
```

### **Check Health:**
```bash
curl http://localhost:5001/api/health
```

### **Get All Status:**
```bash
curl http://localhost:5001/api/status
```

## 🎯 **Industry Best Practices**

✅ **Real-time Monitoring:** Live status updates
✅ **Error Handling:** Graceful failure management
✅ **Performance Optimization:** Background updates
✅ **Security:** CORS enabled for API access
✅ **Scalability:** Modular design for easy expansion
✅ **User Experience:** Intuitive interface with clear indicators
✅ **Documentation:** Comprehensive guides and examples
✅ **Logging:** Detailed activity tracking
✅ **Health Checks:** Regular system validation
✅ **Fallback Support:** Multiple provider options

## 🔗 **Integration**

The dashboard integrates with:
- **Main Server:** Port 5000 for agent testing
- **Database:** SQLite for status persistence
- **Providers:** 23+ AI service APIs
- **Agents:** 13 specialized AI agents

## 📞 **Support**

For issues or questions:
1. Check the logs in the dashboard
2. Verify server connections
3. Review provider configurations
4. Test individual endpoints

---

**🎛️ Dashboard Status:** ✅ **RUNNING**  
**📊 Monitoring:** 23+ Providers, 13 Agents  
**🌐 URL:** http://localhost:5001  
**🔗 Main Server:** http://localhost:5000
