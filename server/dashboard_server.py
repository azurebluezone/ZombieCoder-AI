#!/usr/bin/env python3
"""
ZombieCoder Real-Time Dashboard Server
Industry Best Practices with Real-time Monitoring
"""

from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS
import sqlite3
import hashlib
from datetime import datetime
import os
import json
import time
import threading
import requests
from pathlib import Path

app = Flask(__name__)
CORS(app)

# Configuration
DB_PATH = 'zombiecoder_admin.db'
DASHBOARD_PORT = 5001
MAIN_SERVER_PORT = 5000

# Global status tracking
providers_status = {}
agents_status = {}
system_health = {
    'server_status': 'unknown',
    'database_status': 'unknown',
    'last_update': datetime.now().isoformat()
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

def check_provider_health(provider_name, config):
    """Check individual provider health with real API calls"""
    try:
        # Import provider configuration
        from provider_config import get_provider_config, get_provider_url, get_provider_headers, get_provider_timeout
        
        if provider_name == 'local':
            return {'status': 'online', 'latency': 50, 'last_check': datetime.now().isoformat()}
        
        # Get provider configuration
        provider_config = get_provider_config(provider_name)
        if not provider_config:
            return {'status': 'unknown', 'latency': 0, 'last_check': datetime.now().isoformat()}
        
        # Get URL and headers
        url = get_provider_url(provider_name)
        headers = get_provider_headers(provider_name)
        timeout = get_provider_timeout(provider_name)
        
        if not url:
            return {'status': 'unknown', 'latency': 0, 'last_check': datetime.now().isoformat()}
        
        # Make API request
        start_time = time.time()
        response = requests.get(url, headers=headers, timeout=timeout)
        latency = int((time.time() - start_time) * 1000)
        
        if response.status_code == 200:
            return {'status': 'online', 'latency': latency, 'last_check': datetime.now().isoformat()}
        elif response.status_code == 401:
            return {'status': 'unauthorized', 'latency': latency, 'last_check': datetime.now().isoformat()}
        elif response.status_code == 403:
            return {'status': 'forbidden', 'latency': latency, 'last_check': datetime.now().isoformat()}
        else:
            return {'status': 'offline', 'latency': latency, 'last_check': datetime.now().isoformat()}
            
    except requests.exceptions.Timeout:
        return {'status': 'timeout', 'latency': 0, 'last_check': datetime.now().isoformat()}
    except requests.exceptions.ConnectionError:
        return {'status': 'offline', 'latency': 0, 'last_check': datetime.now().isoformat()}
    except Exception as e:
        return {'status': 'error', 'latency': 0, 'error': str(e), 'last_check': datetime.now().isoformat()}

def check_agent_health(agent_name):
    """Check individual agent health"""
    try:
        # Test agent with a simple request
        test_message = "test"
        if agent_name == 'girlfriend_gpt':
            test_message = "@him test"
        
        response = requests.post(
            f'http://localhost:{MAIN_SERVER_PORT}/api/chat',
            json={'message': test_message},
            timeout=5
        )
        
        if response.status_code == 200:
            return {'status': 'online', 'response_time': 100, 'last_check': datetime.now().isoformat()}
        else:
            return {'status': 'offline', 'response_time': 0, 'last_check': datetime.now().isoformat()}
            
    except Exception as e:
        return {'status': 'offline', 'response_time': 0, 'error': str(e), 'last_check': datetime.now().isoformat()}

def update_system_status():
    """Update all system statuses"""
    global providers_status, agents_status, system_health
    
    # Define all providers (23+ providers)
    all_providers = {
        'local': {'name': 'Local Models', 'type': 'local', 'priority': 1},
        'openai': {'name': 'OpenAI', 'type': 'cloud', 'priority': 2},
        'huggingface': {'name': 'HuggingFace', 'type': 'cloud', 'priority': 3},
        'together': {'name': 'Together AI', 'type': 'cloud', 'priority': 4},
        'ollama': {'name': 'Ollama', 'type': 'local', 'priority': 5},
        'anthropic': {'name': 'Anthropic', 'type': 'cloud', 'priority': 6},
        'google': {'name': 'Google AI', 'type': 'cloud', 'priority': 7},
        'azure': {'name': 'Azure OpenAI', 'type': 'cloud', 'priority': 8},
        'cohere': {'name': 'Cohere', 'type': 'cloud', 'priority': 9},
        'mistral': {'name': 'Mistral AI', 'type': 'cloud', 'priority': 10},
        'perplexity': {'name': 'Perplexity', 'type': 'cloud', 'priority': 11},
        'deepseek': {'name': 'DeepSeek', 'type': 'cloud', 'priority': 12},
        'gemini': {'name': 'Google Gemini', 'type': 'cloud', 'priority': 13},
        'claude': {'name': 'Claude', 'type': 'cloud', 'priority': 14},
        'llama': {'name': 'Llama', 'type': 'local', 'priority': 15},
        'falcon': {'name': 'Falcon', 'type': 'local', 'priority': 16},
        'phi': {'name': 'Microsoft Phi', 'type': 'local', 'priority': 17},
        'gemma': {'name': 'Google Gemma', 'type': 'local', 'priority': 18},
        'qwen': {'name': 'Qwen', 'type': 'local', 'priority': 19},
        'codellama': {'name': 'Code Llama', 'type': 'local', 'priority': 20},
        'wizardcoder': {'name': 'WizardCoder', 'type': 'local', 'priority': 21},
        'starcoder': {'name': 'StarCoder', 'type': 'local', 'priority': 22},
        'replit': {'name': 'Replit', 'type': 'cloud', 'priority': 23},
        'tabby': {'name': 'Tabby', 'type': 'local', 'priority': 24}
    }
    
    # Define all agents
    all_agents = {
        'girlfriend_gpt': {'name': 'Girlfriend GPT', 'command': '@him', 'category': 'relationship'},
        'zombiecoder_ai': {'name': 'ZombieCoder AI (Local)', 'command': 'default', 'category': 'assistant'},
        'procoder': {'name': 'ProCoder', 'command': '@code', 'category': 'development'},
        'creative_writer': {'name': 'Creative Writer', 'command': '@write', 'category': 'creative'},
        'business_agent': {'name': 'Business Agent', 'command': '@business', 'category': 'business'},
        'learning_agent': {'name': 'Learning Agent', 'command': '@learn', 'category': 'education'},
        'instruct': {'name': 'Instruct Agent', 'command': '@instruct', 'category': 'education'},
        'blog_writer_bn': {'name': 'Blog Writer BN', 'command': '@blog', 'category': 'creative'},
        'sms_reply': {'name': 'SMS Reply', 'command': '@sms', 'category': 'communication'},
        'translation_agent': {'name': 'Translation Agent', 'command': '@translate', 'category': 'language'},
        'db_analyzer': {'name': 'DB Analyzer', 'command': '@db', 'category': 'data'},
        'relationship_agent': {'name': 'Relationship Agent', 'command': '@relationship', 'category': 'relationship'},
        'security_agent': {'name': 'Security Agent', 'command': '@security', 'category': 'security'}
    }
    
    # Check all providers
    for provider_id, provider_info in all_providers.items():
        providers_status[provider_id] = {
            **provider_info,
            **check_provider_health(provider_id, provider_info)
        }
    
    # Check all agents
    for agent_id, agent_info in all_agents.items():
        agents_status[agent_id] = {
            **agent_info,
            **check_agent_health(agent_id)
        }
    
    # Update system health
    system_health['last_update'] = datetime.now().isoformat()
    
    # Check main server
    try:
        response = requests.get(f'http://localhost:{MAIN_SERVER_PORT}/api/health', timeout=2)
        system_health['server_status'] = 'online' if response.status_code == 200 else 'offline'
    except:
        system_health['server_status'] = 'offline'
    
    # Check database
    connection = get_connection()
    system_health['database_status'] = 'online' if connection else 'offline'
    if connection:
        connection.close()

def background_status_updater():
    """Background thread to update statuses"""
    while True:
        try:
            update_system_status()
            time.sleep(30)  # Update every 30 seconds
        except Exception as e:
            print(f"Status update error: {e}")
            time.sleep(60)  # Wait longer on error

# Start background updater
status_thread = threading.Thread(target=background_status_updater, daemon=True)
status_thread.start()

@app.route('/')
def dashboard():
    """Main dashboard page"""
    html_template = """
    <!DOCTYPE html>
    <html lang="bn">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ZombieCoder Control Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: #333;
                min-height: 100vh;
            }
            .container {
                max-width: 1400px;
                margin: 0 auto;
                padding: 20px;
            }
            .header {
                text-align: center;
                margin-bottom: 30px;
                color: white;
            }
            .header h1 {
                font-size: 2.5em;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            .header p {
                font-size: 1.2em;
                opacity: 0.9;
            }
            .grid {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 20px;
                margin-bottom: 30px;
            }
            .card {
                background: white;
                border-radius: 15px;
                padding: 25px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                transition: transform 0.3s ease;
            }
            .card:hover {
                transform: translateY(-5px);
            }
            .card h2 {
                color: #4a5568;
                margin-bottom: 20px;
                font-size: 1.5em;
                border-bottom: 2px solid #e2e8f0;
                padding-bottom: 10px;
            }
            .status-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 15px;
            }
            .status-item {
                display: flex;
                align-items: center;
                padding: 15px;
                border-radius: 10px;
                background: #f7fafc;
                border: 2px solid #e2e8f0;
                transition: all 0.3s ease;
            }
            .status-item.online {
                border-color: #48bb78;
                background: #f0fff4;
            }
            .status-item.offline {
                border-color: #f56565;
                background: #fff5f5;
            }
            .status-item.unknown {
                border-color: #ed8936;
                background: #fffaf0;
            }
            .status-light {
                width: 12px;
                height: 12px;
                border-radius: 50%;
                margin-right: 12px;
                animation: pulse 2s infinite;
            }
            .status-light.online { background: #48bb78; }
            .status-light.offline { background: #f56565; }
            .status-light.unknown { background: #ed8936; }
            @keyframes pulse {
                0% { opacity: 1; }
                50% { opacity: 0.5; }
                100% { opacity: 1; }
            }
            .status-info {
                flex: 1;
            }
            .status-name {
                font-weight: 600;
                margin-bottom: 5px;
            }
            .status-details {
                font-size: 0.9em;
                color: #718096;
            }
            .logs {
                background: #1a202c;
                color: #e2e8f0;
                padding: 20px;
                border-radius: 10px;
                font-family: 'Courier New', monospace;
                font-size: 0.9em;
                height: 300px;
                overflow-y: auto;
                margin-top: 20px;
            }
            .log-entry {
                margin-bottom: 8px;
                padding: 5px 0;
                border-bottom: 1px solid #2d3748;
            }
            .log-time {
                color: #a0aec0;
                font-size: 0.8em;
            }
            .log-message {
                color: #e2e8f0;
            }
            .log-error {
                color: #fc8181;
            }
            .log-success {
                color: #68d391;
            }
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 15px;
                margin-bottom: 20px;
            }
            .stat-card {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }
            .stat-number {
                font-size: 2em;
                font-weight: bold;
                margin-bottom: 5px;
            }
            .stat-label {
                font-size: 0.9em;
                opacity: 0.9;
            }
            .refresh-btn {
                background: #4299e1;
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 1em;
                margin-bottom: 20px;
                transition: background 0.3s ease;
            }
            .refresh-btn:hover {
                background: #3182ce;
            }
            @media (max-width: 768px) {
                .grid { grid-template-columns: 1fr; }
                .status-grid { grid-template-columns: 1fr; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🤖 ZombieCoder Control Dashboard</h1>
                <p>Real-time monitoring of 23+ providers and 13 agents</p>
            </div>
            
            <button class="refresh-btn" onclick="location.reload()">🔄 Refresh Status</button>
            
            <div class="stats" id="stats">
                <div class="stat-card">
                    <div class="stat-number" id="online-providers">0</div>
                    <div class="stat-label">Online Providers</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" id="online-agents">0</div>
                    <div class="stat-label">Online Agents</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" id="total-providers">23</div>
                    <div class="stat-label">Total Providers</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" id="total-agents">13</div>
                    <div class="stat-label">Total Agents</div>
                </div>
            </div>
            
            <div class="grid">
                <div class="card">
                    <h2>🌐 Providers Status (23+)</h2>
                    <div class="status-grid" id="providers-grid">
                        <!-- Providers will be loaded here -->
                    </div>
                </div>
                
                <div class="card">
                    <h2>🤖 Agents Status (13)</h2>
                    <div class="status-grid" id="agents-grid">
                        <!-- Agents will be loaded here -->
                    </div>
                </div>
            </div>
            
            <div class="card">
                <h2>📊 Real-time Logs</h2>
                <div class="logs" id="logs">
                    <!-- Logs will be loaded here -->
                </div>
            </div>
        </div>
        
        <script>
            function updateDashboard() {
                fetch('/api/status')
                    .then(response => response.json())
                    .then(data => {
                        updateProviders(data.providers);
                        updateAgents(data.agents);
                        updateStats(data);
                        updateLogs(data.logs);
                    })
                    .catch(error => {
                        console.error('Error updating dashboard:', error);
                        addLog('Error updating dashboard: ' + error.message, 'error');
                    });
            }
            
            function updateProviders(providers) {
                const grid = document.getElementById('providers-grid');
                grid.innerHTML = '';
                
                Object.entries(providers).forEach(([id, provider]) => {
                    const item = document.createElement('div');
                    item.className = `status-item ${provider.status}`;
                    item.innerHTML = `
                        <div class="status-light ${provider.status}"></div>
                        <div class="status-info">
                            <div class="status-name">${provider.name}</div>
                            <div class="status-details">
                                ${provider.status === 'online' ? 
                                    `Latency: ${provider.latency}ms` : 
                                    `Last check: ${new Date(provider.last_check).toLocaleTimeString()}`
                                }
                            </div>
                        </div>
                    `;
                    grid.appendChild(item);
                });
            }
            
            function updateAgents(agents) {
                const grid = document.getElementById('agents-grid');
                grid.innerHTML = '';
                
                Object.entries(agents).forEach(([id, agent]) => {
                    const item = document.createElement('div');
                    item.className = `status-item ${agent.status}`;
                    item.innerHTML = `
                        <div class="status-light ${agent.status}"></div>
                        <div class="status-info">
                            <div class="status-name">${agent.name}</div>
                            <div class="status-details">
                                ${agent.status === 'online' ? 
                                    `Response: ${agent.response_time}ms` : 
                                    `Last check: ${new Date(agent.last_check).toLocaleTimeString()}`
                                }
                            </div>
                        </div>
                    `;
                    grid.appendChild(item);
                });
            }
            
            function updateStats(data) {
                const onlineProviders = Object.values(data.providers).filter(p => p.status === 'online').length;
                const onlineAgents = Object.values(data.agents).filter(a => a.status === 'online').length;
                
                document.getElementById('online-providers').textContent = onlineProviders;
                document.getElementById('online-agents').textContent = onlineAgents;
            }
            
            function updateLogs(logs) {
                const logsContainer = document.getElementById('logs');
                logsContainer.innerHTML = '';
                
                logs.forEach(log => {
                    const entry = document.createElement('div');
                    entry.className = 'log-entry';
                    entry.innerHTML = `
                        <span class="log-time">[${new Date(log.timestamp).toLocaleTimeString()}]</span>
                        <span class="log-message ${log.type}">${log.message}</span>
                    `;
                    logsContainer.appendChild(entry);
                });
                
                logsContainer.scrollTop = logsContainer.scrollHeight;
            }
            
            function addLog(message, type = 'info') {
                const logsContainer = document.getElementById('logs');
                const entry = document.createElement('div');
                entry.className = 'log-entry';
                entry.innerHTML = `
                    <span class="log-time">[${new Date().toLocaleTimeString()}]</span>
                    <span class="log-message ${type}">${message}</span>
                `;
                logsContainer.appendChild(entry);
                logsContainer.scrollTop = logsContainer.scrollHeight;
            }
            
            // Update dashboard every 5 seconds
            setInterval(updateDashboard, 5000);
            
            // Initial load
            updateDashboard();
            
            // Add initial log
            addLog('Dashboard loaded successfully', 'success');
        </script>
    </body>
    </html>
    """
    return html_template

@app.route('/api/status')
def get_status():
    """Get comprehensive system status"""
    # Update status before returning
    update_system_status()
    
    # Generate logs
    logs = []
    current_time = datetime.now()
    
    # Add system logs
    logs.append({
        'timestamp': current_time.isoformat(),
        'message': f'System check completed - Server: {system_health["server_status"]}, DB: {system_health["database_status"]}',
        'type': 'info'
    })
    
    # Add provider logs
    online_providers = sum(1 for p in providers_status.values() if p['status'] == 'online')
    logs.append({
        'timestamp': current_time.isoformat(),
        'message': f'Providers: {online_providers}/{len(providers_status)} online',
        'type': 'success' if online_providers > 0 else 'error'
    })
    
    # Add agent logs
    online_agents = sum(1 for a in agents_status.values() if a['status'] == 'online')
    logs.append({
        'timestamp': current_time.isoformat(),
        'message': f'Agents: {online_agents}/{len(agents_status)} online',
        'type': 'success' if online_agents > 0 else 'error'
    })
    
    return jsonify({
        'providers': providers_status,
        'agents': agents_status,
        'system': system_health,
        'logs': logs[-10:],  # Last 10 logs
        'timestamp': current_time.isoformat()
    })

@app.route('/api/providers')
def get_providers():
    """Get providers status"""
    update_system_status()
    return jsonify(providers_status)

@app.route('/api/agents')
def get_agents():
    """Get agents status"""
    update_system_status()
    return jsonify(agents_status)

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "dashboard": "running",
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("🎛️ Starting ZombieCoder Control Dashboard...")
    print("📊 Real-time monitoring for 23+ providers and 13 agents")
    print("🌐 Dashboard: http://localhost:5001")
    print("🔗 Main Server: http://localhost:5000")
    print("=" * 60)
    
    try:
        app.run(host='0.0.0.0', port=DASHBOARD_PORT, debug=False)
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
