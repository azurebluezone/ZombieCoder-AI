#!/usr/bin/env python3
"""
ZombieCoder AI Simple Server
যেখানে কোড ও কথা বলে
আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব
"""

import os
import sys
import json
import logging
import threading
import time
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Server state management
class SimpleServerState:
    def __init__(self):
        self.is_running = False
        self.start_time = None
        self.server_info = {
            "name": "ZombieCoder AI",
            "slogan": "যেখানে কোড ও কথা বলে",
            "personal_slogan": "আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব",
            "version": "2.0.0",
            "status": "initializing"
        }
    
    def start_server(self):
        """Start the server"""
        self.is_running = True
        self.start_time = datetime.now()
        self.server_info["status"] = "running"
        logger.info("✅ Main Server started on port 5000")
        return True
    
    def get_status(self):
        """Get server status"""
        uptime = "0s"
        if self.start_time:
            uptime = str(datetime.now() - self.start_time).split('.')[0]
        
        return {
            "is_running": self.is_running,
            "uptime": uptime,
            "server_info": self.server_info
        }

# Initialize server state
server_state = SimpleServerState()

# HTML template for home page
HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ZombieCoder AI - যেখানে কোড ও কথা বলে</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            padding: 40px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        .header {
            text-align: center;
            margin-bottom: 40px;
        }
        .title {
            font-size: 3em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
        }
        .slogan {
            font-size: 1.5em;
            margin-bottom: 20px;
            opacity: 0.9;
        }
        .personal-slogan {
            font-size: 1.2em;
            font-style: italic;
            opacity: 0.8;
        }
        .status-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 40px;
        }
        .status-card {
            background: rgba(255, 255, 255, 0.2);
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            transition: transform 0.3s ease;
        }
        .status-card:hover {
            transform: translateY(-5px);
        }
        .status-title {
            font-size: 1.5em;
            margin-bottom: 15px;
            font-weight: bold;
        }
        .status-value {
            font-size: 1.2em;
            margin-bottom: 10px;
        }
        .status-description {
            font-size: 0.9em;
            opacity: 0.8;
        }
        .api-links {
            margin-top: 40px;
            text-align: center;
        }
        .api-link {
            display: inline-block;
            margin: 10px;
            padding: 15px 25px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            text-decoration: none;
            color: white;
            transition: all 0.3s ease;
        }
        .api-link:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: scale(1.05);
        }
        .success {
            color: #4CAF50;
        }
        .warning {
            color: #FF9800;
        }
        .error {
            color: #F44336;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1 class="title">🖥️ ZombieCoder AI</h1>
            <p class="slogan">যেখানে কোড ও কথা বলে</p>
            <p class="personal-slogan">আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব</p>
        </div>
        
        <div class="status-grid">
            <div class="status-card">
                <div class="status-title">🚀 সার্ভার স্ট্যাটাস</div>
                <div class="status-value success">✅ চালু</div>
                <div class="status-description">সার্ভার সফলভাবে চালু হয়েছে</div>
            </div>
            
            <div class="status-card">
                <div class="status-title">⏱️ আপটাইম</div>
                <div class="status-value">{{ uptime }}</div>
                <div class="status-description">সার্ভার চালু হওয়ার সময়</div>
            </div>
            
            <div class="status-card">
                <div class="status-title">🔗 পোর্ট</div>
                <div class="status-value">5000</div>
                <div class="status-description">সার্ভার পোর্ট</div>
            </div>
            
            <div class="status-card">
                <div class="status-title">🌐 URL</div>
                <div class="status-value">http://localhost:5000</div>
                <div class="status-description">সার্ভার URL</div>
            </div>
        </div>
        
        <div class="api-links">
            <h2>🔗 API এন্ডপয়েন্টস</h2>
            <a href="/health" class="api-link">🏥 Health Check</a>
            <a href="/api/vscode/status" class="api-link">💻 VS Code Status</a>
            <a href="/api/vscode/agents" class="api-link">🤖 Agents</a>
            <a href="/api/state/status" class="api-link">📊 State Status</a>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Home page with server status"""
    status = server_state.get_status()
    return render_template_string(HOME_TEMPLATE, uptime=status['uptime'])

@app.route('/health')
def health_check():
    """Health check endpoint"""
    try:
        status = server_state.get_status()
    return jsonify({
            "status": "healthy",
            "server": "ZombieCoder AI",
            "slogan": "যেখানে কোড ও কথা বলে",
            "personal_slogan": "আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব",
            "database": "sqlite (local)",
            "timestamp": datetime.now().isoformat(),
            "uptime": status['uptime']
        })
    except Exception as e:
        logger.error(f"❌ Health check error: {e}")
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500

@app.route('/api/state/status')
def get_state_status():
    """Get server state status"""
    return jsonify(server_state.get_status())

@app.route('/api/vscode/status')
def vscode_status():
    """VS Code status endpoint"""
    return jsonify({
        "success": True,
        "status": "connected",
        "server": "ZombieCoder AI",
        "slogan": "যেখানে কোড ও কথা বলে",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/vscode/agents')
def vscode_agents():
    """VS Code agents endpoint"""
    return jsonify({
        "success": True,
        "agents": [
            {"name": "code_generator", "status": "available"},
            {"name": "code_reviewer", "status": "available"},
            {"name": "code_explainer", "status": "available"},
            {"name": "code_fixer", "status": "available"}
        ],
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/vscode/chat', methods=['POST'])
def vscode_chat():
    """VS Code chat endpoint"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        return jsonify({
            "success": True,
            "response": f"আমাদের সিস্টেম থেকে উত্তর: {message}",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/analyze', methods=['POST'])
def vscode_analyze():
    """VS Code analyze endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        return jsonify({
            "success": True,
            "message": "Code analysis completed",
            "analysis": f"Analyzed code: {len(code)} characters",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/generate-docs', methods=['POST'])
def vscode_generate_docs():
    """VS Code generate docs endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        return jsonify({
            "success": True,
            "message": "Documentation generated",
            "docs": f"Generated docs for {len(code)} characters of code",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/optimize', methods=['POST'])
def vscode_optimize():
    """VS Code optimize endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        return jsonify({
            "success": True,
            "message": "Code optimized",
            "optimized_code": f"Optimized version of {len(code)} characters",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/fix', methods=['POST'])
def vscode_fix():
    """VS Code fix endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        return jsonify({
            "success": True,
            "message": "Code fixed",
            "fixed_code": f"Fixed version of {len(code)} characters",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
            return jsonify({
                "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/explain', methods=['POST'])
def vscode_explain():
    """VS Code explain endpoint"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        return jsonify({
            "success": True,
            "message": "Code explained",
            "explanation": f"Explanation for {len(code)} characters of code",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == '__main__':
    # Start main server
    server_state.start_server()
    
    logger.info("🚀 Starting ZombieCoder AI Server...")
    logger.info("📍 Server will be available at: http://localhost:5000")
    logger.info("📍 State Menu: http://localhost:5000")
    logger.info("📍 Health check: http://localhost:5000/health")
    logger.info("📍 VS Code API endpoints: http://localhost:5000/api/vscode/*")
    
    # Run the Flask app
    app.run(host='0.0.0.0', port=5000, debug=True) 