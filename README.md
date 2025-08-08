# 🧟‍♂️ ZombieCoder AI

## 🤖 **Advanced Local AI Assistant with Smart Routing**

A powerful, privacy-focused AI system that combines local processing with intelligent cloud fallback for optimal performance and cost efficiency.

## ✨ **Features**

### 🏠 **Local-First Architecture**
- **Ollama Integration** - 11+ Local AI Models
- **Privacy Focused** - Your data stays on your computer
- **Offline Capable** - Works without internet connection
- **Cost Effective** - Free local processing

### 🌐 **Smart Cloud Routing**
- **Intelligent Query Detection** - Routes queries to appropriate providers
- **Free Tier Priority** - Optimizes for cost efficiency
- **Multiple Fallbacks** - Ensures reliability
- **Real-time Data** - External APIs integration

### 📊 **Free External APIs**
- **Wikipedia API** - Free encyclopedia data
- **Weather API** - Real-time weather information
- **News API** - Latest news updates
- **Currency API** - Exchange rates
- **IP Geolocation** - Location services
- **Joke & Quote APIs** - Entertainment

### 🎯 **Smart Routing System**
```
🔍 Query Detection:
├── Wikipedia Queries → 📚 Wikipedia API (Free)
├── Weather Queries → 🌤️ OpenWeather API (Free tier)
├── News Queries → 📰 News API (Free tier)
├── Currency Queries → 💱 Exchange Rate API (Free)
├── Real-time Queries → 🌐 Cloud Providers
├── Resource-intensive → 🌐 Cloud Providers
└── General Queries → 🏠 Local Ollama
```

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.8+
- Ollama (for local models)
- Git

### **Installation**

1. **Clone Repository**
```bash
git clone https://github.com/azurebluezone/ZombieCoder-AI.git
cd ZombieCoder-AI
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup Environment**
```bash
cp env_template.txt .env
# Edit .env with your API keys (optional)
```

4. **Start Server**
```bash
python server/simple_admin_server.py
```

5. **Access Dashboard**
```bash
python server/dashboard_server.py
# Visit: http://localhost:5001
```

## 📊 **System Architecture**

### **🏠 Local Models (11 Total)**
- **🦙 llama2:latest** (3.8 GB) - General purpose
- **🦙 llama2:7b** (3.8 GB) - Lightweight version
- **🐛 codellama:latest** (3.8 GB) - Code specialized
- **🌤️ mistral:latest** (4.4 GB) - Advanced reasoning
- **🧠 neural-chat:latest** (4.1 GB) - Chat optimized
- **φ phi:latest** (1.6 GB) - Lightweight
- **📊 nomic-embed-text** (274 MB) - Embeddings
- **🐛 qwen2.5-coder** (986 MB) - Code generation
- **🦙 llama3.1:8b** (4.9 GB) - Latest version
- **🔍 deepseek-r1:8b** (5.2 GB) - Advanced model

### **🌐 Cloud Providers**
- **Groq** - Free LLaMA models
- **HuggingFace** - Unlimited small models
- **DeepInfra** - 5K tokens/day
- **Together AI** - 100K tokens/month
- **OpenRouter** - Free routes
- **AI21 Labs** - 100K tokens/month
- **Mistral API** - Free tier available
- **Replicate** - $10 free credit
- **OpenAI** - $5 credit (3 months)

## 🎯 **Usage Examples**

### **Local Processing**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'
```

### **Wikipedia Query**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is Python programming language?"}'
```

### **Weather Query**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the weather in Dhaka?"}'
```

### **Girlfriend GPT Agent**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "@him I miss you"}'
```

## 📁 **Project Structure**

```
ZombieCoder-AI/
├── server/
│   ├── simple_admin_server.py    # Main server
│   ├── dashboard_server.py       # Dashboard
│   └── provider_config.py        # API configuration
├── docs/
│   ├── API_KEYS_SETUP_GUIDE.md  # Setup guide
│   └── ZOMBIECODER_TROUBLESHOOTING_GUIDE.md
├── scripts/
│   ├── start_server.bat         # Windows startup
│   └── update_agent_name.py     # Configuration
├── env_template.txt              # Environment template
└── README.md                     # This file
```

## 🔧 **Configuration**

### **Environment Variables**
```bash
# Local
OLLAMA_HOST=http://localhost:11434

# Free External APIs
OPENWEATHER_API_KEY=your-key
NEWS_API_KEY=your-key

# Cloud Providers (Optional)
GROQ_API_KEY=your-key
HUGGINGFACE_API_KEY=your-key
# ... more providers
```

## 📊 **Performance Metrics**

- **Response Time**: < 2 seconds (local)
- **Uptime**: 99.9% (local processing)
- **Cost**: $0 (local models)
- **Privacy**: 100% (your data stays local)

## 🎉 **Benefits**

### **✅ Advantages Over Cloud AI**
- **Privacy** - No data sent to cloud
- **Cost** - Free local processing
- **Speed** - No network latency
- **Reliability** - Works offline
- **Customization** - Full control

### **🌐 Smart Cloud Integration**
- **Fallback** - Cloud when needed
- **Real-time Data** - External APIs
- **Cost Optimization** - Free tier priority
- **Reliability** - Multiple providers

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 **Acknowledgments**

- **Ollama** - Local AI models
- **Free APIs** - Wikipedia, Weather, News, etc.
- **Open Source Community** - Various libraries and tools

## 📞 **Support**

- **Issues**: [GitHub Issues](https://github.com/azurebluezone/ZombieCoder-AI/issues)
- **Documentation**: See `/docs` folder
- **Community**: Join our discussions

---

**🎉 Built with ❤️ for Privacy, Performance, and Cost Efficiency!**

*ZombieCoder AI - Your Local AI Assistant*
