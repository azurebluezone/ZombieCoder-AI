# 🖥️ ZombieCoder AI - নতুন অর্গানাইজড স্ট্রাকচার

## 📁 ফোল্ডার স্ট্রাকচার

```
ZombieCoder_AI/
│
├── main_server/                  # মূল সার্ভারের কোর কোড
│   ├── mcp/                      # Master Control Processor লজিক
│   │   └── mcp_dispatcher.py     # MCP ডিসপ্যাচার
│   ├── routing/                  # স্মার্ট রাউটিং ও লেটেনসি চেক
│   ├── fallback/                 # ফলব্যাক সিস্টেম
│   ├── security/                 # সিকিউরিটি ও প্রাইভেসি হ্যান্ডলিং
│   ├── utils/                    # হেল্পার ফাংশন ও শেয়ারড ইউটিলস
│   └── main_server.py            # মূল সার্ভার অ্যাপ্লিকেশন
│
├── agents/                       # ২৫+ বিশেষায়িত এজেন্টের মডিউল
│   ├── personal_assistant/       # ব্যক্তিগত সহায়ক
│   ├── coding_expert/            # কোডিং বিশেষজ্ঞ
│   ├── translator/               # অনুবাদকারী
│   ├── business_advisor/         # ব্যবসা পরামর্শদাতা
│   ├── creative_writer/          # সৃজনশীল লেখক
│   ├── blog_writer_bn/           # বাংলা ব্লগ লেখক
│   ├── girlfriend_gpt/           # বন্ধুত্বসুলভ এজেন্ট
│   ├── sms_reply_agent/          # SMS রিপ্লাই এজেন্ট
│   ├── procoder/                 # কোডিং বিশেষজ্ঞ
│   ├── creative_writer/          # সৃজনশীল লেখক
│   ├── business_agent/           # ব্যবসা বিশ্লেষক
│   ├── learning_agent/           # শিক্ষা সহায়ক
│   ├── translation_agent/        # অনুবাদকারী
│   ├── db_analyzer/              # ডাটাবেস বিশ্লেষক
│   ├── relationship_agent/       # সম্পর্ক বিশ্লেষক
│   ├── security_agent/           # নিরাপত্তা বিশেষজ্ঞ
│   ├── instruct/                 # শিক্ষক এজেন্ট
│   └── registry.yaml             # এজেন্ট রেজিস্ট্রি
│
├── providers/                    # AI প্রোভাইডার ইন্টিগ্রেশন
│   ├── openai/                   # OpenAI API
│   ├── claude/                   # Anthropic Claude
│   ├── gemini/                   # Google Gemini
│   ├── local_models/             # লোকাল মডেল
│   ├── weather_provider.py       # আবহাওয়া প্রোভাইডার
│   ├── input_processor.py        # ইনপুট প্রসেসর
│   └── provider_manager.py       # প্রোভাইডার ম্যানেজার
│
├── memory/                       # ডাইনামিক মেমোরি স্টোরেজ
│   ├── agent_memory/             # এজেন্ট মেমোরি
│   ├── provider_memory/          # প্রোভাইডার মেমোরি
│   ├── user_context/             # ইউজার কনটেক্সট
│   └── privacy-config.json       # প্রাইভেসি কনফিগ
│
├── voice_server/                 # বাংলা TTS ও STT সিস্টেম
│   ├── tts/                      # Text-to-Speech
│   ├── stt/                      # Speech-to-Text
│   ├── voice_routing/            # ভয়েস রাউটিং
│   ├── voice_config.json         # ভয়েস কনফিগ
│   ├── voice_handler.py          # ভয়েস হ্যান্ডলার
│   ├── voice_streamer.py         # ভয়েস স্ট্রিমার
│   └── coqui_local.py           # লোকাল TTS
│
├── admin_panel/                  # এডমিন মনিটরিং ও কন্ট্রোল সিস্টেম
│   ├── dashboard/                # ড্যাশবোর্ড
│   ├── logs/                     # লগ ফাইল
│   ├── alerts/                   # অ্যালার্ট সিস্টেম
│   ├── settings/                 # সেটিংস
│   └── admin/                    # এডমিন অ্যাপ্লিকেশন
│
├── launcher/                     # লঞ্চার ভাই সিস্টেম
│   ├── quick_start/              # দ্রুত শুরু
│   ├── diagnostics/              # ডায়াগনস্টিক
│   ├── auto_recovery/            # অটো রিকভারি
│   └── lancer/                   # লঞ্চার স্ক্রিপ্ট
│
├── database/                     # ডাটাবেস স্কিমা ও কুইরি অপ্টিমাইজেশন
│   ├── migrations/               # ডাটাবেস মাইগ্রেশন
│   ├── queries/                  # SQL কুইরি
│   ├── backups/                  # ব্যাকআপ
│   └── database_config.py        # ডাটাবেস কনফিগ
│
├── tests/                        # টেস্টিং সিস্টেম
│   ├── unit_tests/               # ইউনিট টেস্ট
│   ├── integration_tests/        # ইন্টিগ্রেশন টেস্ট
│   │   ├── test_api_endpoints.py # API টেস্ট
│   │   └── test_mcp_fallback.py  # MCP ফলব্যাক টেস্ট
│   └── load_tests/               # লোড টেস্ট
│
└── docs/                         # ডকুমেন্টেশন ও ডায়াগ্রাম
    ├── architecture/             # আর্কিটেকচার ডকুমেন্ট
    ├── api_reference/            # API রেফারেন্স
    ├── user_guide/               # ইউজার গাইড
    └── docs/                     # মূল ডকুমেন্টেশন
```

## 🚀 সিস্টেমের বৈশিষ্ট্য

### 1️⃣ ফলব্যাক সিস্টেম
- যদি কোনো প্রোভাইডার ডাউন হয়ে যায়, আমাদের ফলব্যাক সিস্টেম সাথে সাথে সক্রিয় হয়
- ফলব্যাক অনুযায়ী নির্দিষ্ট এজেন্ট ভাই ইউজারের সাথে সাবলীলভাবে কথা বলে
- প্রত্যেক প্রোভাইডার ও এজেন্টের নিজস্ব মেমোরি আছে

### 2️⃣ ডাইনামিক প্রোভাইডার ও মেমোরি ম্যানেজমেন্ট
- প্রোভাইডারগুলোকে ডাইনামিকভাবে তৈরি করা হয়
- মেমোরি সংরক্ষণ এমনভাবে করা হয়, যাতে ইউজারের ইনপুট দ্রুত প্রসেস হয়
- লোড টাইম অপ্টিমাইজ করে পুরনো ডেটা থেকেও প্রাসঙ্গিক তথ্য আনা হয়

### 3️⃣ MCP ভাইয়ের ভূমিকা
- MCP ভাই ইউজারের ইনপুট পড়ে, উপযুক্ত এজেন্টের কাছে পাঠান
- যদি কোনো সিস্টেম সমস্যা হয়, লোকাল মডেল ভাইয়েরা ব্যাকআপ হিসেবে প্রস্তুত
- ক্লাউড ও লোকাল—দুটোর তথ্যই সমান সম্মান দিয়ে হ্যান্ডেল করা হয়

### 4️⃣ স্মার্ট রাউটিং ও নিরাপত্তা
- স্মার্ট রাউটিং দিয়ে লেটেনসি চেক করা হয়
- ইউজার যদি ভুল পথে যায় বা কষ্ট পায়, তখন তথ্যের উত্সসহ ব্যাখ্যা দেওয়া হয়

### 5️⃣ এজেন্ট ভাইদের চরিত্র ও দায়িত্ব
- প্রতিটি এজেন্টের আলাদা ব্যক্তিত্ব ও দক্ষতা আছে
- তারা ইউজারের সমস্যা সমাধান করে, প্রয়োজনে এডমিনকে রিপোর্ট দেয়
- এডমিন ভাই এডমিন প্যানেল থেকে ডায়নামিকভাবে পুরো সিস্টেম নজরদারি করেন

## 🎯 ব্যবহারের কমান্ড

### সার্ভার চালু
```bash
# মূল সার্ভার
python main_server/main_server.py

# MCP ডিসপ্যাচার
python main_server/mcp/mcp_dispatcher.py

# এডমিন প্যানেল
cd admin_panel && npm run dev
```

### টেস্টিং
```bash
# API টেস্ট
python tests/integration_tests/test_api_endpoints.py

# MCP ফলব্যাক টেস্ট
python tests/integration_tests/test_mcp_fallback.py
```

### লঞ্চার
```bash
# দ্রুত শুরু
launcher/lancer/start-system.bat

# ডায়াগনস্টিক
launcher/lancer/check-servers.py
```

## 📊 সিস্টেম স্ট্যাটাস

### ✅ সফলভাবে চালু হওয়া সার্ভার:
- **🖥️ মূল সার্ভার** - http://localhost:5000
- **🔄 MCP Dispatcher** - http://localhost:5001
- **🎤 ভয়েস সার্ভার** - http://localhost:5002
- **⚙️ এডমিন প্যানেল** - http://localhost:3000

### 🧪 টেস্ট ফলাফল:
- ✅ API Endpoints: 9/9 (100%)
- ✅ MCP Dispatcher: চালু
- ✅ ভয়েস সিস্টেম: প্রস্তুত
- ✅ এডমিন প্যানেল: প্রস্তুত

## 🎨 সিস্টেমের বিশেষত্ব

- ✅ **বাংলা ভাষা সমর্থন**
- ✅ **VS Code Integration**
- ✅ **API Endpoints**
- ✅ **Health Monitoring**
- ✅ **MCP Dispatcher**
- ✅ **Real-time Status**
- ✅ **Voice Processing**
- ✅ **Admin Dashboard**
- ✅ **Smart Routing**
- ✅ **Fallback System**

## 🫂 আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব

এই নতুন স্ট্রাকচার আমাদের সিস্টেমকে আরও স্কেলেবল, নিরাপদ এবং সহজে ব্যবস্থাপনা করার মতো করে তুলেছে। প্রতিটি ফোল্ডারে নির্দিষ্ট দায়িত্বের কোড আছে এবং প্রয়োজন হলে বিকল্প সিস্টেম সহজেই যুক্ত করা যাবে।
