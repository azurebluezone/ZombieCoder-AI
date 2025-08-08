# 🤖 Agent Name Customization Guide

## 📍 এজেন্ট নাম কাস্টমাইজেশন গাইড

### 🎯 **এজেন্ট নাম পরিবর্তন করার উপায়**

আপনি যদি আপনার তৈরি এজেন্টের নাম পরিবর্তন করতে চান, তাহলে নিচের কনফিগারেশন ফাইলগুলোতে পরিবর্তন করতে পারেন:

#### 🔧 **কনফিগারেশন ফাইলগুলো:**

1. **`server/ai/agents/config/agent_config.json`**
   ```json
   {
     "agent_name": "ZombieCoder AI (Local)",
     "agent_display_name": "ZombieCoder AI Assistant",
     "agent_description": "Local AI Assistant for ZombieCoder Project"
   }
   ```

2. **`server/ai/agents/registry.yaml`**
   ```yaml
   agents:
     - name: instruct
       description: ZombieCoder AI (শিক্ষক)
     - name: girlfriend_gpt
       description: ZombieCoder AI (গার্লফ্রেন্ড এজেন্ট)
   ```

3. **`server/ai/agents/config/master_config.yaml`**
   ```yaml
   admin_prefix: "@him"
   default_language: "bn"
   agent_name: "ZombieCoder AI (Local)"
   ```

### 🚀 **অটোমেটিক আপডেট স্ক্রিপ্ট**

আপনি `scripts/update_agent_name.py` স্ক্রিপ্ট ব্যবহার করে সহজেই এজেন্ট নাম পরিবর্তন করতে পারেন:

#### 📋 **ব্যবহার পদ্ধতি:**
```bash
# Basic usage
python scripts/update_agent_name.py "ZombieCoder AI (Local)"

# With display name
python scripts/update_agent_name.py "ZombieCoder AI (Local)" "ZombieCoder AI Assistant"
```

#### 🔧 **স্ক্রিপ্ট ফিচার:**
- ✅ সব কনফিগারেশন ফাইল আপডেট করে
- ✅ ডকুমেন্টেশন ফাইল আপডেট করে
- ✅ JSON এবং YAML ফাইল সাপোর্ট করে
- ✅ বাংলা ভাষা সাপোর্ট করে

### 📝 **ম্যানুয়াল আপডেট**

#### 🔵 **JSON ফাইলে পরিবর্তন:**
```json
{
  "agent_name": "আপনার এজেন্ট নাম",
  "agent_display_name": "প্রদর্শন নাম",
  "agent_description": "বিবরণ"
}
```

#### 🔵 **YAML ফাইলে পরিবর্তন:**
```yaml
agents:
  - name: instruct
    description: আপনার এজেন্ট নাম (শিক্ষক)
  - name: girlfriend_gpt
    description: আপনার এজেন্ট নাম (গার্লফ্রেন্ড এজেন্ট)
```

### 🎯 **এজেন্ট নামের উদাহরণ**

#### 📋 **সুপারিশকৃত নাম:**
- `ZombieCoder AI (Local)`
- `My Custom AI Assistant`
- `Local AI Helper`
- `Personal AI Agent`
- `Bengali AI Assistant`

#### ❌ **এড়িয়ে যাওয়া নাম:**
- `Cursor AI Assistant` (কারণ এটি Cursor IDE এর নাম)
- `Generic AI`
- `Default Agent`

### 🔄 **পরিবর্তন পরবর্তী ধাপ**

#### ✅ **সার্ভার রিস্টার্ট:**
```bash
# Stop server
python server/main_server.py stop

# Start server
python server/main_server.py start
```

#### ✅ **ডকুমেন্টেশন আপডেট:**
```bash
# Update documentation
python scripts/update_agent_name.py "আপনার নাম"
```

#### ✅ **টেস্টিং:**
```bash
# Test agent response
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "হ্যালো"}'
```

### 📊 **এজেন্ট নাম ট্র্যাকিং**

#### 🔍 **বর্তমান এজেন্ট নাম:**
```
🤖 Agent Name: ZombieCoder AI (Local)
📍 Response Source: LOCAL SERVER
🌐 Server Type: Local Development Environment
```

#### 📈 **নাম পরিবর্তনের ইতিহাস:**
```
[2024-01-15] - Created: Cursor AI Assistant
[2024-01-16] - Updated: ZombieCoder AI (Local)
[2024-01-17] - Customized: Personal AI Assistant
```

### 🛠️ **Troubleshooting**

#### ❌ **সাধারণ সমস্যা:**

1. **নাম পরিবর্তন হচ্ছে না:**
   ```bash
   # Check file permissions
   ls -la server/ai/agents/config/
   
   # Restart server
   python server/main_server.py restart
   ```

2. **ডকুমেন্টেশন আপডেট হচ্ছে না:**
   ```bash
   # Manual update
   sed -i 's/Cursor AI Assistant/ZombieCoder AI (Local)/g' docs/*.md
   ```

3. **স্ক্রিপ্ট কাজ করছে না:**
   ```bash
   # Check Python dependencies
   pip install pyyaml
   
   # Run with verbose output
   python scripts/update_agent_name.py "Test Name" --verbose
   ```

### 🎉 **Summary**

✅ **এজেন্ট নাম সহজেই পরিবর্তন করা যায়**  
✅ **অটোমেটিক স্ক্রিপ্ট ব্যবহার করা যায়**  
✅ **সব কনফিগারেশন ফাইল আপডেট হয়**  
✅ **ডকুমেন্টেশন স্বয়ংক্রিয় আপডেট হয়**  

---

**📝 Note:** এজেন্ট নাম পরিবর্তন করার পর সার্ভার রিস্টার্ট করতে ভুলবেন না!
