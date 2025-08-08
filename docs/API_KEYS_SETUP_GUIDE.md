# API Keys Setup Guide for ZombieCoder AI - Free Tier Priority

## 🔑 **Free External APIs (No API Keys Needed!)**

### **🎯 Free APIs (Ready to Use):**

```
✅ Wikipedia API - Free (No API key needed)
✅ Currency Exchange API - Free (No API key needed)  
✅ IP Geolocation API - Free (No API key needed)
✅ Joke API - Free (No API key needed)
✅ Quote API - Free (No API key needed)
✅ Country Info API - Free (No API key needed)
```

### **🔑 Free APIs (API Keys Needed):**

| Provider | Free Tier | Key Link |
|----------|-----------|----------|
| **OpenWeather** | 1000 calls/day | https://openweathermap.org/api |
| **News API** | 100 requests/day | https://newsapi.org/register |

## 🔑 **Free Tier Cloud Provider Setup**

### **🎯 Free Tier Priority Order:**

```
1. Ollama (Local) - ✅ Always Free (Offline)
2. Groq - 🔑 Free LLaMA models
3. HuggingFace - 🔑 Unlimited small models  
4. DeepInfra - 🔑 5K tokens/day
5. Together AI - 🔑 100K tokens/month
6. OpenRouter - 🔑 Free routes
7. AI21 Labs - 🔑 100K tokens/month
8. Mistral API - 🔑 Free tier available
9. Replicate - 🔑 $10 free credit
10. OpenAI - 🔑 $5 credit (3 months)
```

### **📋 API Keys সংগ্রহ করুন:**

| Provider | Free Tier | Key Link |
|----------|-----------|----------|
| **Groq** | Free LLaMA models | https://console.groq.com/keys |
| **HuggingFace** | Unlimited small models | https://huggingface.co/settings/tokens |
| **DeepInfra** | 5K tokens/day | https://deepinfra.com/ |
| **Together AI** | 100K tokens/month | https://together.ai/settings/api-keys |
| **OpenRouter** | Free routes | https://openrouter.ai/keys |
| **AI21 Labs** | 100K tokens/month | https://studio.ai21.com/account/api-key |
| **Mistral API** | Free tier available | https://mistral.ai/ |
| **Replicate** | $10 free credit | https://replicate.com/account |
| **OpenAI** | $5 credit (3 months) | https://platform.openai.com/api-keys |

### **⚙️ API Keys সেটআপ:**

1. **env_template.txt** ফাইল খুলুন
2. আপনার API keys যোগ করুন:
   ```bash
   # Local
   OLLAMA_HOST=http://localhost:11434

   # Free External APIs (API keys needed)
   OPENWEATHER_API_KEY=your-openweather-key
   NEWS_API_KEY=your-news-api-key

   # Free Tier Cloud Providers (Priority Order)
   GROQ_API_KEY=your-groq-key
   HUGGINGFACE_API_KEY=your-hf-key
   DEEPINFRA_API_KEY=your-deepinfra-key
   TOGETHER_API_KEY=your-together-key
   OPENROUTER_API_KEY=your-openrouter-key
   AI21_API_KEY=your-ai21-key
   MISTRAL_API_KEY=your-mistral-key
   REPLICATE_API_KEY=your-replicate-key
   OPENAI_API_KEY=your-openai-key
   ```
3. ফাইলটি `.env` নামে সেভ করুন

### **🧪 টেস্টিং:**

```bash
# Test Wikipedia (No API key needed)
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is Python programming language?"}'

# Test Currency (No API key needed)
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the current USD to BDT exchange rate?"}'

# Test Weather (API key needed)
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the weather in Dhaka?"}'

# Test News (API key needed)
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the latest news?"}'
```

### **📊 Smart Routing System:**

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

### **📊 Dashboard Status:**

- ✅ **Online:** API key configured and working
- ❌ **Offline:** API key missing or invalid
- 🟡 **Unknown:** API key not configured

### **💰 Cost Benefits:**

1. **6 Free APIs** work without any API keys
2. **First 3-4 cloud providers** handle most requests
3. **OpenAI credit saved** for important tasks
4. **Always free local backup** with Ollama
5. **Multiple fallbacks** ensure reliability

### **🔒 Security:**

- Never commit API keys to Git
- Use environment variables
- Keep keys secure and private
- `.env` ফাইল কখনো GitHub এ আপলোড কোরো না

### **🚀 Quick Setup:**

```bash
# 1. Copy template
cp env_template.txt .env

# 2. Edit with your keys
notepad .env

# 3. Restart server
python server/simple_admin_server.py
```

---

**🎯 Result:** After setup, you'll get smart routing with 6 free APIs + all free tier providers with cost optimization!
