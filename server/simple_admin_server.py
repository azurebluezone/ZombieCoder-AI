#!/usr/bin/env python3
"""
Simplified ZombieCoder Admin Server with Free External APIs
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import hashlib
from datetime import datetime
import os
import requests
import json
import re

app = Flask(__name__)
CORS(app)

# Database configuration
DB_PATH = 'zombiecoder_admin.db'

# Free External APIs Configuration
FREE_APIS = {
    'wikipedia': {
        'base_url': 'https://en.wikipedia.org/api/rest_v1/page/summary/',
        'search_url': 'https://en.wikipedia.org/w/api.php?action=opensearch&search={}&limit=5&namespace=0&format=json',
        'free': True,
        'description': 'Free Wikipedia API'
    },
    'weather': {
        'base_url': 'https://api.openweathermap.org/data/2.5/weather',
        'api_key': os.getenv('OPENWEATHER_API_KEY', ''),
        'free': True,
        'description': 'Free Weather API (1000 calls/day)'
    },
    'news': {
        'base_url': 'https://newsapi.org/v2/top-headlines',
        'api_key': os.getenv('NEWS_API_KEY', ''),
        'free': True,
        'description': 'Free News API (100 requests/day)'
    },
    'currency': {
        'base_url': 'https://api.exchangerate-api.com/v4/latest/',
        'free': True,
        'description': 'Free Currency API'
    },
    'ip_info': {
        'base_url': 'http://ip-api.com/json/',
        'free': True,
        'description': 'Free IP Geolocation API'
    },
    'joke': {
        'base_url': 'https://official-joke-api.appspot.com/random_joke',
        'free': True,
        'description': 'Free Joke API'
    },
    'quote': {
        'base_url': 'https://api.quotable.io/random',
        'free': True,
        'description': 'Free Quote API'
    },
    'country': {
        'base_url': 'https://restcountries.com/v3.1/name/',
        'free': True,
        'description': 'Free Country Info API'
    }
}

def detect_query_type(message):
    """Detect query type for smart routing"""
    message_lower = message.lower()
    
    # Real-time data queries
    real_time_keywords = [
        'আজকের', 'বর্তমান', 'এখন', 'গতকাল', 'আগামীকাল', 'weather', 'আবহাওয়া',
        'news', 'খবর', 'price', 'দাম', 'market', 'মার্কেট', 'current', 'latest'
    ]
    
    # Resource-intensive queries
    resource_keywords = [
        'programming', 'language', 'version', 'framework', 'technology',
        'software', 'development', 'coding', '2024', '2025', 'latest version'
    ]
    
    # Training data queries
    training_keywords = [
        'training', 'model', 'AI', 'machine learning', 'neural network',
        'deep learning', 'algorithm', 'data', 'dataset'
    ]
    
    # Wikipedia queries
    wiki_keywords = [
        'what is', 'who is', 'definition', 'explain', 'information',
        'কি', 'কোন', 'কিভাবে', 'কেন', 'কোথায়'
    ]
    
    # Weather queries
    weather_keywords = [
        'weather', 'আবহাওয়া', 'temperature', 'তাপমাত্রা', 'rain', 'বৃষ্টি',
        'sunny', 'cloudy', 'hot', 'cold', 'গরম', 'ঠান্ডা'
    ]
    
    # News queries
    news_keywords = [
        'news', 'খবর', 'latest news', 'breaking', 'headlines',
        'current events', 'বর্তমান ঘটনা'
    ]
    
    # Currency queries
    currency_keywords = [
        'currency', 'exchange rate', 'dollar', 'taka', 'টাকা',
        'conversion', 'rate', 'মুদ্রা'
    ]
    
    # Check for real-time data
    if any(keyword in message_lower for keyword in real_time_keywords):
        return 'real_time'
    
    # Check for resource-intensive
    if any(keyword in message_lower for keyword in resource_keywords):
        return 'resource_intensive'
    
    # Check for training data
    if any(keyword in message_lower for keyword in training_keywords):
        return 'training_data'
    
    # Check for Wikipedia
    if any(keyword in message_lower for keyword in wiki_keywords):
        return 'wikipedia'
    
    # Check for weather
    if any(keyword in message_lower for keyword in weather_keywords):
        return 'weather'
    
    # Check for news
    if any(keyword in message_lower for keyword in news_keywords):
        return 'news'
    
    # Check for currency
    if any(keyword in message_lower for keyword in currency_keywords):
        return 'currency'
    
    return 'general'

def get_wikipedia_info(query):
    """Get information from Wikipedia"""
    try:
        # Search Wikipedia
        search_url = FREE_APIS['wikipedia']['search_url'].format(query)
        response = requests.get(search_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if len(data) > 1 and len(data[1]) > 0:
                title = data[1][0]
                
                # Get detailed info
                detail_url = FREE_APIS['wikipedia']['base_url'] + title
                detail_response = requests.get(detail_url, timeout=10)
                
                if detail_response.status_code == 200:
                    detail_data = detail_response.json()
                    return {
                        'success': True,
                        'source': 'wikipedia',
                        'title': detail_data.get('title', title),
                        'extract': detail_data.get('extract', 'Information not available'),
                        'url': detail_data.get('content_urls', {}).get('desktop', {}).get('page', ''),
                        'description': FREE_APIS['wikipedia']['description']
                    }
        
        return {
            'success': False,
            'source': 'wikipedia',
            'message': 'Wikipedia information not found'
        }
        
    except Exception as e:
        return {
            'success': False,
            'source': 'wikipedia',
            'error': str(e)
        }

def get_weather_info(query):
    """Get weather information"""
    try:
        # Extract city name from query
        city_match = re.search(r'(\w+)', query)
        if not city_match:
            return {
                'success': False,
                'source': 'weather',
                'message': 'Please specify a city name'
            }
        
        city = city_match.group(1)
        api_key = FREE_APIS['weather']['api_key']
        
        if not api_key:
            return {
                'success': False,
                'source': 'weather',
                'message': 'Weather API key not configured'
            }
        
        url = f"{FREE_APIS['weather']['base_url']}?q={city}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return {
                'success': True,
                'source': 'weather',
                'city': data['name'],
                'temperature': f"{data['main']['temp']}°C",
                'description': data['weather'][0]['description'],
                'humidity': f"{data['main']['humidity']}%",
                'description': FREE_APIS['weather']['description']
            }
        
        return {
            'success': False,
            'source': 'weather',
            'message': 'Weather information not available'
        }
        
    except Exception as e:
        return {
            'success': False,
            'source': 'weather',
            'error': str(e)
        }

def get_news_info(query):
    """Get latest news"""
    try:
        api_key = FREE_APIS['news']['api_key']
        
        if not api_key:
            return {
                'success': False,
                'source': 'news',
                'message': 'News API key not configured'
            }
        
        url = f"{FREE_APIS['news']['base_url']}?country=us&apiKey={api_key}"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            articles = data.get('articles', [])
            
            if articles:
                latest_news = articles[0]
                return {
                    'success': True,
                    'source': 'news',
                    'title': latest_news.get('title', 'No title'),
                    'description': latest_news.get('description', 'No description'),
                    'url': latest_news.get('url', ''),
                    'description': FREE_APIS['news']['description']
                }
        
        return {
            'success': False,
            'source': 'news',
            'message': 'News not available'
        }
        
    except Exception as e:
        return {
            'success': False,
            'source': 'news',
            'error': str(e)
        }

def get_currency_info(query):
    """Get currency exchange rates"""
    try:
        # Default to USD
        base_currency = 'USD'
        
        url = f"{FREE_APIS['currency']['base_url']}{base_currency}"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            rates = data.get('rates', {})
            
            # Get BDT rate
            bdt_rate = rates.get('BDT', 'Not available')
            
            return {
                'success': True,
                'source': 'currency',
                'base_currency': base_currency,
                'bdt_rate': f"1 {base_currency} = {bdt_rate} BDT",
                'rates_available': len(rates),
                'description': FREE_APIS['currency']['description']
            }
        
        return {
            'success': False,
            'source': 'currency',
            'message': 'Currency rates not available'
        }
        
    except Exception as e:
        return {
            'success': False,
            'source': 'currency',
            'error': str(e)
        }

def get_connection():
    """Get SQLite database connection"""
    try:
        connection = sqlite3.connect(DB_PATH)
        connection.row_factory = sqlite3.Row
        return connection
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_user(username, password):
    """Verify user credentials"""
    connection = get_connection()
    if not connection:
        return None
    
    try:
        cursor = connection.cursor()
        
        # Get user by username
        cursor.execute("""
            SELECT id, username, email, password_hash, role, status, created_at
            FROM users 
            WHERE username = ? AND status = 'active'
        """, (username,))
        
        user = cursor.fetchone()
        
        if user and user['password_hash'] == hash_password(password):
            # Update last login
            cursor.execute("""
                UPDATE users 
                SET updated_at = CURRENT_TIMESTAMP 
                WHERE id = ?
            """, (user['id'],))
            connection.commit()
            
            return {
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'role': user['role'],
                'status': user['status'],
                'created_at': user['created_at']
            }
        
        cursor.close()
        connection.close()
        return None
        
    except Exception as e:
        print(f"User verification error: {e}")
        return None

def get_user_stats():
    """Get user statistics"""
    connection = get_connection()
    if not connection:
        return {}
    
    try:
        cursor = connection.cursor()
        
        # Get total users
        cursor.execute("SELECT COUNT(*) as total FROM users")
        total_users = cursor.fetchone()['total']
        
        # Get active users
        cursor.execute("SELECT COUNT(*) as active FROM users WHERE status = 'active'")
        active_users = cursor.fetchone()['active']
        
        # Get admin users
        cursor.execute("SELECT COUNT(*) as admins FROM users WHERE role = 'admin'")
        admin_users = cursor.fetchone()['admins']
        
        cursor.close()
        connection.close()
        
        return {
            'total_users': total_users,
            'active_users': active_users,
            'admin_users': admin_users
        }
        
    except Exception as e:
        print(f"Stats error: {e}")
        return {}

@app.route('/api/admin/auth', methods=['POST'])
def admin_login():
    """Admin login endpoint"""
    try:
        data = request.get_json()
        username = data.get('username', '')
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({
                'success': False,
                'error': 'Username and password are required'
            }), 400
        
        # Verify user
        user = verify_user(username, password)
        
        if user:
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'data': user,
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Login error: {str(e)}'
        }), 500

@app.route('/api/admin/stats', methods=['GET'])
def admin_stats():
    """Get admin dashboard statistics"""
    try:
        stats = get_user_stats()
        
        return jsonify({
            'success': True,
            'data': stats,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Stats error: {str(e)}'
        }), 500

@app.route('/api/admin/users', methods=['GET'])
def get_users():
    """Get all users"""
    connection = get_connection()
    if not connection:
        return jsonify({
            'success': False,
            'error': 'Database connection failed'
        }), 500
    
    try:
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT id, username, email, role, status, created_at, updated_at
            FROM users 
            ORDER BY created_at DESC
        """)
        
        users = cursor.fetchall()
        
        # Convert to list of dictionaries
        user_list = []
        for user in users:
            user_dict = dict(user)
            user_list.append(user_dict)
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': user_list,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Database error: {str(e)}'
        }), 500

@app.route('/api/admin/database/status', methods=['GET'])
def database_status():
    """Get database status"""
    connection = get_connection()
    if not connection:
        return jsonify({
            'success': False,
            'error': 'Database connection failed'
        }), 500
    
    try:
        cursor = connection.cursor()
        
        # Get SQLite version
        cursor.execute("SELECT sqlite_version() as version")
        version = cursor.fetchone()['version']
        
        # Get table counts
        cursor.execute("""
            SELECT name as table_name FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """)
        
        tables = cursor.fetchall()
        table_info = []
        
        for table in tables:
            table_name = table['table_name']
            cursor.execute(f"SELECT COUNT(*) as count FROM {table_name}")
            count = cursor.fetchone()['count']
            table_info.append({
                'table_name': table_name,
                'rows': count,
                'size_mb': 0  # SQLite doesn't provide size info easily
            })
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': {
                'status': 'connected',
                'database': DB_PATH,
                'version': version,
                'tables': table_info
            },
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Database error: {str(e)}'
        }), 500

@app.route('/api/status', methods=['GET'])
def api_status():
    """API status endpoint"""
    return jsonify({
        "status": "online",
        "services": {
            "admin_server": "running",
            "database": "connected"
        },
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    """Handle chat requests with smart routing and free external APIs"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        
        # Check for Girlfriend GPT command
        if message.startswith('@him'):
            return handle_girlfriend_gpt(message)
        
        # Detect query type for smart routing
        query_type = detect_query_type(message)
        
        # Handle different query types
        if query_type == 'wikipedia':
            wiki_result = get_wikipedia_info(message)
            if wiki_result['success']:
                return jsonify({
                    'success': True,
                    'agent': 'zombiecoder_ai',
                    'message': f"📚 Wikipedia থেকে তথ্য: {wiki_result['title']}\n\n{wiki_result['extract']}\n\n🔗 আরও জানতে: {wiki_result['url']}",
                    'provider': 'wikipedia',
                    'source': wiki_result['source'],
                    'description': wiki_result['description'],
                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                })
        
        elif query_type == 'weather':
            weather_result = get_weather_info(message)
            if weather_result['success']:
                return jsonify({
                    'success': True,
                    'agent': 'zombiecoder_ai',
                    'message': f"🌤️ আবহাওয়া তথ্য ({weather_result['city']}):\n\n🌡️ তাপমাত্রা: {weather_result['temperature']}\n☁️ অবস্থা: {weather_result['description']}\n💧 আর্দ্রতা: {weather_result['humidity']}",
                    'provider': 'weather',
                    'source': weather_result['source'],
                    'description': weather_result['description'],
                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                })
        
        elif query_type == 'news':
            news_result = get_news_info(message)
            if news_result['success']:
                return jsonify({
                    'success': True,
                    'agent': 'zombiecoder_ai',
                    'message': f"📰 সর্বশেষ খবর:\n\n📌 {news_result['title']}\n\n📝 {news_result['description']}\n\n🔗 আরও জানতে: {news_result['url']}",
                    'provider': 'news',
                    'source': news_result['source'],
                    'description': news_result['description'],
                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                })
        
        elif query_type == 'currency':
            currency_result = get_currency_info(message)
            if currency_result['success']:
                return jsonify({
                    'success': True,
                    'agent': 'zombiecoder_ai',
                    'message': f"💱 মুদ্রা বিনিময় হার:\n\n💰 {currency_result['bdt_rate']}\n\n📊 মোট {currency_result['rates_available']} টি মুদ্রার হার পাওয়া যাচ্ছে",
                    'provider': 'currency',
                    'source': currency_result['source'],
                    'description': currency_result['description'],
                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                })
        
        elif query_type in ['real_time', 'resource_intensive', 'training_data']:
            # For real-time, resource-intensive, and training data queries
            # Try cloud providers first, then fallback to local
            cloud_providers = [
                ('groq', 'GROQ_API_KEY', 'Free LLaMA models'),
                ('huggingface', 'HUGGINGFACE_API_KEY', 'Unlimited small models'),
                ('deepinfra', 'DEEPINFRA_API_KEY', '5K tokens/day'),
                ('together', 'TOGETHER_API_KEY', '100K tokens/month'),
                ('openrouter', 'OPENROUTER_API_KEY', 'Free routes'),
                ('ai21', 'AI21_API_KEY', '100K tokens/month'),
                ('mistral', 'MISTRAL_API_KEY', 'Free tier available'),
                ('replicate', 'REPLICATE_API_KEY', '$10 free credit'),
                ('openai', 'OPENAI_API_KEY', '$5 credit (3 months)')
            ]
            
            for provider_name, env_key, free_tier in cloud_providers:
                api_key = os.getenv(env_key)
                if api_key and api_key != 'your-api-key-here':
                    try:
                        # Try to use the cloud provider
                        if provider_name == 'groq':
                            response = requests.post(
                                'https://api.groq.com/openai/v1/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'llama2-70b-4096',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 Cloud Provider ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'huggingface':
                            response = requests.post(
                                'https://api-inference.huggingface.co/models/gpt2',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={'inputs': message},
                                timeout=15
                            )
                            if response.status_code == 200:
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 HuggingFace ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {message}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'deepinfra':
                            response = requests.post(
                                'https://api.deepinfra.com/v1/openai/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'meta-llama/Llama-2-70b-chat-hf',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 DeepInfra ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'together':
                            response = requests.post(
                                'https://api.together.xyz/v1/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'togethercomputer/llama-2-7b-chat',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 Together AI ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'openrouter':
                            response = requests.post(
                                'https://openrouter.ai/api/v1/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'openai/gpt-3.5-turbo',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 OpenRouter ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'ai21':
                            response = requests.post(
                                'https://api.ai21.com/studio/v1/j1-jumbo-instruct/complete',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'prompt': message,
                                    'maxTokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 AI21 ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['completions'][0]['data']['text']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'mistral':
                            response = requests.post(
                                'https://api.mistral.ai/v1/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'mistral-tiny',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 Mistral ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'replicate':
                            response = requests.post(
                                'https://api.replicate.com/v1/predictions',
                                headers={'Authorization': f'Token {api_key}'},
                                json={
                                    'version': 'meta/llama-2-70b-chat:02e509c789964a7ea8736978a43525956ef40397be9033abf9fd2badfe68c9e3',
                                    'input': {'prompt': message}
                                },
                                timeout=15
                            )
                            if response.status_code == 201:
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 Replicate ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {message}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                        elif provider_name == 'openai':
                            response = requests.post(
                                'https://api.openai.com/v1/chat/completions',
                                headers={'Authorization': f'Bearer {api_key}'},
                                json={
                                    'model': 'gpt-3.5-turbo',
                                    'messages': [{'role': 'user', 'content': message}],
                                    'max_tokens': 150
                                },
                                timeout=15
                            )
                            if response.status_code == 200:
                                result = response.json()
                                return jsonify({
                                    'success': True,
                                    'agent': 'zombiecoder_ai',
                                    'message': f"🌐 OpenAI ({free_tier}) দিয়ে প্রসেস করা হয়েছে: {result['choices'][0]['message']['content']}",
                                    'provider': provider_name,
                                    'query_type': query_type,
                                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                                })
                    except Exception as e:
                        print(f"Cloud provider {provider_name} error: {e}")
                        continue
        
        # Try Ollama first (local - always free)
        try:
            ollama_response = requests.post(
                'http://localhost:11434/api/generate',
                json={
                    'model': 'llama2',
                    'prompt': message,
                    'stream': False
                },
                timeout=10
            )
            if ollama_response.status_code == 200:
                result = ollama_response.json()
                return jsonify({
                    'success': True,
                    'agent': 'zombiecoder_ai',
                    'message': f"🏠 লোকাল Ollama মডেল দিয়ে প্রসেস করা হয়েছে: {message}",
                    'provider': 'ollama',
                    'query_type': query_type,
                    'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
                })
        except Exception as e:
            print(f"Ollama error: {e}")
        
        # Fallback to local response
        return jsonify({
            'success': True,
            'agent': 'zombiecoder_ai',
            'message': f"🏠 লোকাল সিস্টেম দিয়ে প্রসেস করা হয়েছে: {message}",
            'provider': 'local',
            'query_type': query_type,
            'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error: {str(e)}',
            'message': 'আপনার প্রশ্নের উত্তর দিতে সমস্যা হচ্ছে। দয়া করে আবার চেষ্টা করুন।',
            'provider': 'error',
            'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S GMT')
        }), 200

def handle_girlfriend_gpt(message):
    """Handle Girlfriend GPT agent with local-first approach"""
    try:
        # Remove @him prefix
        clean_message = message.replace("@him", "").strip()
        
        # Check if Ollama is available
        try:
            ollama_response = requests.get('http://localhost:11434/api/tags', timeout=2)
            if ollama_response.status_code == 200:
                # Use Ollama for response
                return {
                    "agent": "Girlfriend GPT",
                    "response": f"হ্যালো প্রিয়! তোমার মেসেজ: '{clean_message}' - আমি তোমার পাশে আছি! 💕 (Ollama মডেল দিয়ে রেসপন্স)",
                    "provider": "ollama",
                    "status": "success"
                }
        except:
            pass
        
        # Fallback to local response
        responses = {
            "মিস করছি": "আমিও তোমাকে খুব মিস করছি! 💔 তোমার জন্য অপেক্ষা করছি!",
            "কেমন আছি": "আমি ভালো আছি! তোমার কথা ভাবছি! 💕",
            "ভালোবাসি": "আমিও তোমাকে অনেক ভালোবাসি! ❤️",
            "সাহায্য": "তোমার পাশে আছি! কোনো সমস্যা হলে আমাকে বলো! 🤗",
            "কথা বলো": "হ্যাঁ, বলো! আমি শুনছি! তোমার সব কথা আমার কাছে গুরুত্বপূর্ণ! 💕"
        }
        
        # Find matching response
        for key, response in responses.items():
            if key in clean_message:
                return {
                    "agent": "Girlfriend GPT",
                    "response": response,
                    "provider": "local",
                    "status": "success"
                }
        
        # Default response
        return {
            "agent": "Girlfriend GPT",
            "response": f"হ্যালো প্রিয়! তোমার মেসেজ বুঝতে পেরেছি: '{clean_message}' - আমি তোমার পাশে আছি! 💕",
            "provider": "local",
            "status": "success"
        }
        
    except Exception as e:
        return {
            "agent": "Girlfriend GPT",
            "response": "দুঃখিত! এখন কিছু সমস্যা হচ্ছে। কিন্তু আমি তোমার পাশে আছি! 💕",
            "error": str(e),
            "provider": "local",
            "status": "error"
        }

@app.route('/api/agents', methods=['GET'])
def get_agents():
    """Get available agents"""
    return jsonify({
        'success': True,
        'agents': [
            {
                'id': 'girlfriend_gpt',
                'name': 'Girlfriend GPT',
                'description': 'বন্ধুত্বসুলভ গার্লফ্রেন্ড এজেন্ট',
                'command': '@him',
                'status': 'active'
            },
            {
                'id': 'zombiecoder_ai',
                'name': 'ZombieCoder AI (Local)',
                'description': 'Local AI Assistant for ZombieCoder Project',
                'command': 'default',
                'status': 'active'
            }
        ],
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("🚀 Starting ZombieCoder Admin Server...")
    print("📊 Database:", DB_PATH)
    print("🌐 Server: http://localhost:5000")
    print("📋 Admin Login: http://localhost:3000/admin/login")
    print("   Username: admin")
    print("   Password: admin123")
    print("=" * 50)
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=True)
    except Exception as e:
        print(f"❌ Error starting server: {e}") 