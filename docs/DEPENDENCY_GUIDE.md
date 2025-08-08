# 📦 ZombieCoder AI - ডিপেন্ডেন্সি গাইড

## 🎯 এই গাইড কি?

এই গাইডে আমি আপনাকে ZombieCoder AI সিস্টেমের সব ডিপেন্ডেন্সি প্যাকেজ সম্পর্কে বিস্তারিতভাবে বলব। একজন শূন্য অভিজ্ঞতার লোকও বুঝতে পারবে।

## 🔧 Python ডিপেন্ডেন্সি (Backend)

### 🏠 ওয়েব ফ্রেমওয়ার্ক

#### 1. **Flask** (`Flask==2.3.3`)
```python
# কি করে?
- ওয়েব সার্ভার তৈরি করে
- API এন্ডপয়েন্ট হ্যান্ডেল করে
- HTTP রিকোয়েস্ট প্রসেস করে

# কেন লাগে?
- AI সিস্টেমের API সার্ভার চালানোর জন্য
- ব্রাউজার থেকে রিকোয়েস্ট নেওয়ার জন্য
- JSON ডাটা পাঠানোর জন্য

# কিভাবে কাজ করে?
from flask import Flask, jsonify, request
app = Flask(__name__)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    return jsonify({"response": "Hello!"})
```

#### 2. **Flask-CORS** (`Flask-CORS==4.0.0`)
```python
# কি করে?
- Cross-Origin Resource Sharing (CORS) হ্যান্ডেল করে
- ব্রাউজার সিকিউরিটি পলিসি ম্যানেজ করে

# কেন লাগে?
- ফ্রন্টএন্ড (Next.js) থেকে ব্যাকএন্ডে API কল করার জন্য
- ব্রাউজার সিকিউরিটি এরর এড়ানোর জন্য

# কিভাবে কাজ করে?
from flask_cors import CORS
CORS(app)  # সব ডোমেইন থেকে API কল অনুমতি
```

### 🤖 AI এবং মেশিন লার্নিং

#### 3. **OpenAI** (`openai==1.3.0`)
```python
# কি করে?
- ChatGPT API ব্যবহার করে
- টেক্সট জেনারেশন করে
- AI চ্যাট হ্যান্ডেল করে

# কেন লাগে?
- AI এজেন্টদের বুদ্ধিমত্তা দেওয়ার জন্য
- প্রশ্নের উত্তর দেওয়ার জন্য
- টেক্সট প্রসেসিং করার জন্য

# কিভাবে কাজ করে?
import openai
openai.api_key = "your-key"
response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

#### 4. **Anthropic** (`anthropic==0.7.0`)
```python
# কি করে?
- Claude AI API ব্যবহার করে
- উন্নত AI চ্যাট হ্যান্ডেল করে
- দীর্ঘ টেক্সট প্রসেস করে

# কেন লাগে?
- আরও উন্নত AI মডেল ব্যবহার করার জন্য
- দীর্ঘ কনভারসেশন হ্যান্ডেল করার জন্য

# কিভাবে কাজ করে?
import anthropic
client = anthropic.Anthropic(api_key="your-key")
response = client.messages.create(
    model="claude-3-sonnet-20240229",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

#### 5. **Transformers** (`transformers==4.35.0`)
```python
# কি করে?
- Hugging Face AI মডেল লোড করে
- লোকাল AI মডেল ব্যবহার করে
- টেক্সট প্রসেসিং করে

# কেন লাগে?
- ইন্টারনেট ছাড়া AI ব্যবহার করার জন্য
- দ্রুত AI রেসপন্স দেওয়ার জন্য
- কাস্টম AI মডেল ব্যবহার করার জন্য

# কিভাবে কাজ করে?
from transformers import pipeline
classifier = pipeline("text-classification")
result = classifier("I love this movie!")
```

#### 6. **PyTorch** (`torch==2.2.0`)
```python
# কি করে?
- মেশিন লার্নিং মডেল চালায়
- টেনসর অপারেশন করে
- GPU ব্যবহার করে

# কেন লাগে?
- AI মডেল লোড করার জন্য
- দ্রুত কম্পিউটেশন করার জন্য
- GPU অ্যাক্সিলারেশন ব্যবহার করার জন্য

# কিভাবে কাজ করে?
import torch
model = torch.load("model.pth")
output = model(input_tensor)
```

### 🔊 ভয়েস প্রসেসিং

#### 7. **pyttsx3** (`pyttsx3==2.90`)
```python
# কি করে?
- টেক্সট-টু-স্পিচ (TTS) করে
- কম্পিউটার ভয়েস জেনারেট করে
- বিভিন্ন ভয়েস সিলেক্ট করে

# কেন লাগে?
- AI এর কথা শুনানোর জন্য
- ভয়েস ফিডব্যাক দেওয়ার জন্য
- অ্যাক্সেসিবিলিটি ফিচার দেওয়ার জন্য

# কিভাবে কাজ করে?
import pyttsx3
engine = pyttsx3.init()
engine.say("Hello, I am an AI assistant!")
engine.runAndWait()
```

#### 8. **pydub** (`pydub==0.25.1`)
```python
# কি করে?
- অডিও ফাইল প্রসেস করে
- অডিও ফরম্যাট কনভার্ট করে
- অডিও এডিটিং করে

# কেন লাগে?
- ভয়েস ফাইল হ্যান্ডেল করার জন্য
- অডিও কোয়ালিটি অপটিমাইজ করার জন্য
- বিভিন্ন অডিও ফরম্যাট সাপোর্ট করার জন্য

# কিভাবে কাজ করে?
from pydub import AudioSegment
audio = AudioSegment.from_mp3("input.mp3")
audio.export("output.wav", format="wav")
```

#### 9. **gTTS** (`gTTS==2.4.0`)
```python
# কি করে?
- Google Text-to-Speech ব্যবহার করে
- উচ্চ মানের ভয়েস জেনারেট করে
- বিভিন্ন ভাষা সাপোর্ট করে

# কেন লাগে?
- আরও ভালো ভয়েস কোয়ালিটি পাওয়ার জন্য
- বাংলা ভাষা সাপোর্ট করার জন্য
- ক্লাউড-বেসড TTS ব্যবহার করার জন্য

# কিভাবে কাজ করে?
from gtts import gTTS
tts = gTTS(text="Hello in Bengali", lang='bn')
tts.save("output.mp3")
```

### 🗄️ ডাটাবেস

#### 10. **mysql-connector-python** (`mysql-connector-python==8.1.0`)
```python
# কি করে?
- MySQL ডাটাবেসে কানেক্ট করে
- SQL কুয়েরি এক্সিকিউট করে
- ডাটা ম্যানেজ করে

# কেন লাগে?
- ইউজার ডাটা স্টোর করার জন্য
- AI এজেন্ট ডাটা রাখার জন্য
- সিস্টেম লগ স্টোর করার জন্য

# কিভাবে কাজ করে?
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ai_management"
)
cursor = conn.cursor()
cursor.execute("SELECT * FROM users")
```

### 🔧 সিস্টেম টুলস

#### 11. **psutil** (`psutil==5.9.6`)
```python
# কি করে?
- সিস্টেম রিসোর্স মনিটর করে
- প্রসেস ম্যানেজ করে
- মেমরি এবং CPU ব্যবহার দেখে

# কেন লাগে?
- সিস্টেম পারফরম্যান্স চেক করার জন্য
- প্রসেস কিল করার জন্য
- রিসোর্স অপটিমাইজ করার জন্য

# কিভাবে কাজ করে?
import psutil
cpu_percent = psutil.cpu_percent()
memory = psutil.virtual_memory()
```

#### 12. **requests** (`requests==2.31.0`)
```python
# কি করে?
- HTTP রিকোয়েস্ট পাঠায়
- API কল করে
- ওয়েব স্ক্র্যাপিং করে

# কেন লাগে?
- অন্যান্য API সার্ভিস কল করার জন্য
- ওয়েব ডাটা ফেচ করার জন্য
- HTTP কানেকশন হ্যান্ডেল করার জন্য

# কিভাবে কাজ করে?
import requests
response = requests.get("https://api.example.com")
data = response.json()
```

#### 13. **python-dotenv** (`python-dotenv==1.0.0`)
```python
# কি করে?
- .env ফাইল থেকে এনভায়রনমেন্ট ভ্যারিয়েবল লোড করে
- কনফিগারেশন ম্যানেজ করে
- সিক্রেট কীস সুরক্ষিত রাখে

# কেন লাগে?
- API কীস সুরক্ষিত রাখার জন্য
- কনফিগারেশন ম্যানেজ করার জন্য
- ডেভেলপমেন্ট/প্রোডাকশন সেটিংস আলাদা করার জন্য

# কিভাবে কাজ করে?
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

## 🎨 Node.js ডিপেন্ডেন্সি (Frontend)

### 🏗️ ফ্রেমওয়ার্ক

#### 1. **Next.js** (`next: "14.2.16"`)
```javascript
// কি করে?
- React ফ্রেমওয়ার্ক প্রদান করে
- সার্ভার-সাইড রেন্ডারিং করে
- রাউটিং হ্যান্ডেল করে

// কেন লাগে?
- অ্যাডমিন প্যানেল তৈরি করার জন্য
- দ্রুত ওয়েব অ্যাপ্লিকেশন বিল্ড করার জন্য
- SEO অপটিমাইজ করার জন্য

// কিভাবে কাজ করে?
// app/page.tsx
export default function Home() {
  return <h1>Welcome to ZombieCoder AI</h1>
}
```

#### 2. **React** (`react: "^18"`)
```javascript
// কি করে?
- UI কম্পোনেন্ট তৈরি করে
- স্টেট ম্যানেজ করে
- ইন্টারেক্টিভ ইন্টারফেস তৈরি করে

// কেন লাগে?
- ডাইনামিক UI তৈরি করার জন্য
- রিয়েল-টাইম আপডেট করার জন্য
- ইউজার ইন্টারেকশন হ্যান্ডেল করার জন্য

// কিভাবে কাজ করে?
import React, { useState } from 'react'

function ChatComponent() {
  const [message, setMessage] = useState('')
  return (
    <input 
      value={message} 
      onChange={(e) => setMessage(e.target.value)}
    />
  )
}
```

### 🎨 UI লাইব্রেরি

#### 3. **Radix UI** (`@radix-ui/react-*`)
```javascript
// কি করে?
- অ্যাক্সেসিবল UI কম্পোনেন্ট প্রদান করে
- কাস্টমাইজেবল ডিজাইন সিস্টেম
- কিবোর্ড নেভিগেশন সাপোর্ট

// কেন লাগে?
- প্রফেশনাল UI কম্পোনেন্ট ব্যবহার করার জন্য
- অ্যাক্সেসিবিলিটি স্ট্যান্ডার্ড মানার জন্য
- দ্রুত UI ডেভেলপ করার জন্য

// কিভাবে কাজ করে?
import { Button } from '@radix-ui/react-button'
<Button>Click me</Button>
```

#### 4. **Tailwind CSS** (`tailwindcss: "^3.3.0"`)
```css
/* কি করে? */
- ইউটিলিটি-ফার্স্ট CSS ফ্রেমওয়ার্ক
- দ্রুত স্টাইলিং
- রেসপনসিভ ডিজাইন

/* কেন লাগে? */
- দ্রুত UI স্টাইল করার জন্য
- কনসিস্টেন্ট ডিজাইন সিস্টেম
- মোবাইল-ফ্রেন্ডলি লেআউট

/* কিভাবে কাজ করে? */
<div className="bg-blue-500 text-white p-4 rounded-lg">
  Hello World
</div>
```

### 🗄️ ডাটাবেস

#### 5. **SQLite** (`sqlite: "^5.1.1"`)
```javascript
// কি করে?
- লোকাল ডাটাবেস হ্যান্ডেল করে
- SQL কুয়েরি এক্সিকিউট করে
- ডাটা স্টোর করে

// কেন লাগে?
- লোকাল ডাটা স্টোর করার জন্য
- অফলাইন মোড সাপোর্ট করার জন্য
- দ্রুত ডাটা অ্যাক্সেস করার জন্য

// কিভাবে কাজ করে?
import Database from 'sqlite'
const db = await Database.open('ai_management.db')
const users = await db.all('SELECT * FROM users')
```

#### 6. **MySQL2** (`mysql2: "^3.14.2"`)
```javascript
// কি করে?
- MySQL ডাটাবেসে কানেক্ট করে
- SQL কুয়েরি এক্সিকিউট করে
- প্রমিজ-বেসড API প্রদান করে

// কেন লাগে?
- প্রোডাকশন ডাটাবেস ব্যবহার করার জন্য
- বড় ডাটা হ্যান্ডেল করার জন্য
- রিলেশনাল ডাটা ম্যানেজ করার জন্য

// কিভাবে কাজ করে?
import mysql from 'mysql2/promise'
const connection = await mysql.createConnection({
  host: 'localhost',
  user: 'root',
  database: 'ai_management'
})
```

### 📊 ডাটা ভিজ্যুয়ালাইজেশন

#### 7. **Recharts** (`recharts: "^2.8.0"`)
```javascript
// কি করে?
- ইন্টারেক্টিভ চার্ট তৈরি করে
- ডাটা ভিজ্যুয়ালাইজ করে
- রিয়েল-টাইম আপডেট করে

// কেন লাগে?
- সিস্টেম স্ট্যাটাস দেখানোর জন্য
- পারফরম্যান্স মেট্রিক্স দেখানোর জন্য
- ডাটা অ্যানালিটিক্স প্রদান করার জন্য

// কিভাবে কাজ করে?
import { LineChart, Line, XAxis, YAxis } from 'recharts'
<LineChart data={data}>
  <Line type="monotone" dataKey="value" />
</LineChart>
```

### 🎯 ফর্ম হ্যান্ডলিং

#### 8. **React Hook Form** (`react-hook-form: "^7.48.2"`)
```javascript
// কি করে?
- ফর্ম ভ্যালিডেশন করে
- ফর্ম স্টেট ম্যানেজ করে
- পারফরম্যান্স অপটিমাইজ করে

// কেন লাগে?
- ইউজার ইনপুট ভ্যালিডেট করার জন্য
- ফর্ম সাবমিশন হ্যান্ডেল করার জন্য
- ইউজার এক্সপেরিয়েন্স উন্নত করার জন্য

// কিভাবে কাজ করে?
import { useForm } from 'react-hook-form'
const { register, handleSubmit } = useForm()
<form onSubmit={handleSubmit(onSubmit)}>
  <input {...register("username")} />
</form>
```

## 🔧 ইনস্টলেশন গাইড

### Python ডিপেন্ডেন্সি ইনস্টল করা

```bash
# 1. Python ইনস্টল করুন (3.8+)
# https://python.org থেকে ডাউনলোড করুন

# 2. pip আপডেট করুন
python -m pip install --upgrade pip

# 3. ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন
python -m venv venv

# 4. ভার্চুয়াল এনভায়রনমেন্ট অ্যাক্টিভেট করুন
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 5. ডিপেন্ডেন্সি ইনস্টল করুন
pip install -r server/requirements.txt
```

### Node.js ডিপেন্ডেন্সি ইনস্টল করা

```bash
# 1. Node.js ইনস্টল করুন (18+)
# https://nodejs.org থেকে ডাউনলোড করুন

# 2. admin ফোল্ডারে যান
cd admin

# 3. ডিপেন্ডেন্সি ইনস্টল করুন
npm install

# 4. ডেভেলপমেন্ট সার্ভার চালু করুন
npm run dev
```

## 🚨 সাধারণ সমস্যা এবং সমাধান

### Python সমস্যা

#### সমস্যা 1: `ModuleNotFoundError`
```bash
# সমাধান: ভার্চুয়াল এনভায়রনমেন্ট অ্যাক্টিভেট করুন
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

####সমস্যা 2: `pip install` এরর
```bash
# সমাধান: pip আপডেট করুন
python -m pip install --upgrade pip
```

####সমস্যা 3: PyTorch ইনস্টল সমস্যা
```bash
# সমাধান: CPU ভার্সন ইনস্টল করুন
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

### Node.js সমস্যা

####সমস্যা 1: `npm install` এরর
```bash
# সমাধান: node_modules ডিলিট করে আবার ইনস্টল করুন
rm -rf node_modules package-lock.json
npm install
```

####সমস্যা 2: `next dev` এরর
```bash
# সমাধান: .next ফোল্ডার ডিলিট করুন
rm -rf .next
npm run dev
```

####সমস্যা 3: পোর্ট কনফ্লিক্ট
```bash
# সমাধান: অন্য পোর্ট ব্যবহার করুন
npm run dev -- -p 3001
```

## 📊 পারফরম্যান্স টিপস

### Python অপটিমাইজেশন

1. **ভার্চুয়াল এনভায়রনমেন্ট** ব্যবহার করুন
2. **AI মডেল ক্যাশিং** করুন
3. **অ্যাসিঙ্ক প্রোগ্রামিং** ব্যবহার করুন
4. **মেমরি ম্যানেজমেন্ট** করুন

### Node.js অপটিমাইজেশন

1. **Code Splitting** ব্যবহার করুন
2. **Image Optimization** করুন
3. **Bundle Analysis** করুন
4. **Caching** সেটআপ করুন

## 🔒 সিকিউরিটি টিপস

### API কীস সুরক্ষা

```python
# .env ফাইলে রাখুন
OPENAI_API_KEY=your-secret-key
ANTHROPIC_API_KEY=your-secret-key

# কোডে ব্যবহার করুন
import os
api_key = os.getenv("OPENAI_API_KEY")
```

### ডাটাবেস সিকিউরিটি

```sql
-- ইউজার টেবিলে পাসওয়ার্ড হ্যাশ করুন
CREATE TABLE users (
    id INT PRIMARY KEY,
    username VARCHAR(50),
    password_hash VARCHAR(255)  -- প্লেইন টেক্সট নয়
);
```

## 🎯 সারসংক্ষেপ

এই গাইডে আমরা দেখেছি:

✅ **Python ডিপেন্ডেন্সি** - Backend সার্ভার এবং AI সিস্টেম
✅ **Node.js ডিপেন্ডেন্সি** - Frontend অ্যাডমিন প্যানেল
✅ **ইনস্টলেশন প্রক্রিয়া** - ধাপে ধাপে গাইড
✅ **সমস্যা সমাধান** - সাধারণ এরর ফিক্স
✅ **পারফরম্যান্স টিপস** - অপটিমাইজেশন
✅ **সিকিউরিটি** - সুরক্ষা ব্যবস্থা

**মনে রাখবেন**: সব ডিপেন্ডেন্সি সঠিকভাবে ইনস্টল করা গুরুত্বপূর্ণ। একটি ডিপেন্ডেন্সি ভুল হলে পুরো সিস্টেম কাজ নাও করতে পারে।

**শুভ ডেভেলপমেন্ট!** 🚀 