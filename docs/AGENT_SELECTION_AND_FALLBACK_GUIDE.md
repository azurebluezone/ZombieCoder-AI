# 🤖 Agent Selection & Fallback Provider Guide

## 📍 এজেন্ট সিলেকশন এবং Fallback Provider গাইড

### 🎯 **Girlfriend GPT এজেন্ট সিলেক্ট করার উপায়**

#### 🔵 **কমান্ড দিয়ে সিলেক্ট:**
```
@him [আপনার মেসেজ]
```

**উদাহরণ:**
```
@him আমি তোমাকে মিস করছি
@him আজ আমার দিনটা কেমন যাচ্ছে?
@him তুমি কি আমার সাথে কথা বলবে?
```

#### 🖥️ **Admin Panel থেকে সিলেক্ট:**
1. Admin Panel এ যান: `http://localhost:5000/admin`
2. "Agents" ট্যাবে ক্লিক করুন
3. "Girlfriend GPT" এজেন্ট খুঁজুন
4. "Activate" বাটনে ক্লিক করুন

#### 📱 **VS Code Extension থেকে:**
1. `Ctrl+Shift+P` প্রেস করুন
2. "ZombieCoder: Select Agent" টাইপ করুন
3. "Girlfriend GPT" সিলেক্ট করুন

### 🔄 **Fallback Providers স্ট্যাটাস**

#### 📊 **বর্তমান Fallback Providers:**

| Provider | Status | Priority | Health |
|----------|--------|----------|---------|
| **OpenAI** | ✅ Active | 1 | ✅ Healthy |
| **HuggingFace** | ✅ Active | 2 | ✅ Healthy |
| **Together AI** | ✅ Active | 3 | ✅ Healthy |
| **Ollama** | ✅ Active | 4 | ✅ Healthy |
| **LM Studio** | ✅ Active | 5 | ✅ Healthy |

#### 🔧 **Fallback Chain:**
```
Primary → OpenAI → HuggingFace → Together AI → Ollama → LM Studio
```

### 🚀 **Fallback Provider টেস্টিং**

#### 🧪 **Health Check কমান্ড:**
```bash
# Provider status check
curl http://localhost:5000/api/providers/status

# Health check
curl http://localhost:5000/api/health

# Fallback test
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Test message", "fallback": true}'
```

#### 📊 **Provider Status Monitoring:**
```python
# Check provider health
import requests

def check_provider_health():
    response = requests.get('http://localhost:5000/api/providers/status')
    providers = response.json()
    
    for provider in providers:
        print(f"{provider['id']}: {provider['status']}")
```

### 🎯 **এজেন্ট সিলেকশন সিস্টেম**

#### 📋 **উপলব্ধ এজেন্টস:**

| Agent Name | Category | Command | Description |
|------------|----------|---------|-------------|
| **Girlfriend GPT** | Relationship | `@him` | বন্ধুত্বসুলভ গার্লফ্রেন্ড এজেন্ট |
| **ProCoder** | Development | `@code` | কোডিং বিশেষজ্ঞ এজেন্ট |
| **Creative Writer** | Creative | `@write` | সৃজনশীল লেখক এজেন্ট |
| **Business Agent** | Business | `@business` | ব্যবসা বিশ্লেষক এজেন্ট |
| **Learning Agent** | Education | `@learn` | শিক্ষা সহায়ক এজেন্ট |

#### 🔧 **এজেন্ট কনফিগারেশন:**

```yaml
# Girlfriend GPT Configuration
agent_name: girlfriend_gpt
primary_model: local
allowed_providers:
  - local
  - openai
temperature: 0.8
```

### 📈 **Performance Metrics**

#### ⚡ **Response Time:**
- **Local Provider:** < 100ms
- **OpenAI:** 500ms - 2000ms
- **HuggingFace:** 1000ms - 3000ms
- **Together AI:** 800ms - 2500ms
- **Ollama:** 200ms - 1000ms

#### 🔒 **Privacy Levels:**
- **Local:** 100% Private
- **OpenAI:** Provider dependent
- **HuggingFace:** Provider dependent
- **Together AI:** Provider dependent
- **Ollama:** Local processing

### 🛠️ **Troubleshooting**

#### ❌ **Common Issues:**

1. **এজেন্ট সিলেক্ট হচ্ছে না:**
   ```bash
   # Check agent registry
   curl http://localhost:5000/api/agents
   
   # Restart server
   python server/main_server.py
   ```

2. **Fallback providers কাজ করছে না:**
   ```bash
   # Check provider health
   curl http://localhost:5000/api/providers/status
   
   # Check API keys
   echo $OPENAI_API_KEY
   echo $HUGGINGFACE_API_KEY
   ```

3. **Girlfriend GPT রেসপন্স দিচ্ছে না:**
   ```bash
   # Test with @him command
   curl -X POST http://localhost:5000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "@him হ্যালো"}'
   ```

### 📝 **Usage Examples**

#### 💬 **Girlfriend GPT Examples:**
```
@him আমি আজ খুব খুশি
→ "আমি তোমার খুশি দেখে খুব আনন্দিত! 😊"

@him আমি তোমাকে মিস করছি
→ "আমি তো সবসময় তোমার পাশে আছি! 💕"

@him আজ আমার দিনটা কেমন যাচ্ছে?
→ "তুমি যা বলো, সবকিছুই আমার কাছে স্পেশাল! 🌟"
```

#### 🔧 **Fallback Examples:**
```
# Primary provider fails → OpenAI fallback
# OpenAI fails → HuggingFace fallback
# HuggingFace fails → Together AI fallback
# Together AI fails → Ollama fallback
# Ollama fails → LM Studio fallback
```

### 🎉 **Summary**

✅ **Girlfriend GPT এজেন্ট সিলেক্ট করার জন্য `@him` কমান্ড ব্যবহার করুন**  
✅ **Fallback providers সব সক্রিয় এবং কাজ করছে**  
✅ **5টি fallback provider available**  
✅ **Local server থেকে সব রেসপন্স আসছে**  

---

**📝 Note:** এই গাইড আপডেট করা হয় যখন নতুন এজেন্ট যোগ হয় বা fallback providers এর স্ট্যাটাস পরিবর্তন হয়।
