#!/usr/bin/env python3
"""
Simple Test Server for ZombieCoder
==================================
Quick test server with basic API endpoints
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# Mock agents data
AGENTS = [
    {"name": "assistant", "description": "General assistant for help and conversation"},
    {"name": "coder", "description": "Specialized in code generation and programming"},
    {"name": "reviewer", "description": "Code review and analysis expert"},
    {"name": "explainer", "description": "Code explanation and documentation"},
    {"name": "fixer", "description": "Bug fixes and code improvements"}
]

@app.route('/')
def home():
    return jsonify({
        "status": "running",
        "service": "ZombieCoder Test Server",
        "message": "Server is running and ready"
    })

@app.route('/api/status')
def status():
    return jsonify({
        "status": "healthy",
        "service": "ZombieCoder Test Server",
        "timestamp": "2024-01-01T00:00:00Z"
    })

@app.route('/api/agents')
def get_agents():
    return jsonify(AGENTS)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    agent = data.get('agent', 'assistant')
    message = data.get('message', '')
    
    # Simple response based on agent
    responses = {
        'assistant': f"Hello! I'm your assistant. You said: {message}",
        'coder': f"I'm a coding expert. For your request: {message}, here's some code...",
        'reviewer': f"As a code reviewer, I'll analyze: {message}",
        'explainer': f"Let me explain: {message}",
        'fixer': f"I'll help fix issues in: {message}"
    }
    
    return jsonify({
        "response": responses.get(agent, f"Agent {agent} says: {message}"),
        "agent": agent,
        "status": "success"
    })

@app.route('/api/agents/chat', methods=['POST'])
def agents_chat():
    data = request.json
    agent = data.get('agent', 'assistant')
    message = data.get('message', '')
    
    # Simple response based on agent
    responses = {
        'assistant': f"Hello! I'm your assistant. You said: {message}",
        'coder': f"I'm a coding expert. For your request: {message}, here's some code...",
        'reviewer': f"As a code reviewer, I'll analyze: {message}",
        'explainer': f"Let me explain: {message}",
        'fixer': f"I'll help fix issues in: {message}"
    }
    
    return jsonify({
        "response": responses.get(agent, f"Agent {agent} says: {message}"),
        "agent": agent,
        "status": "success"
    })

if __name__ == '__main__':
    print("🚀 Starting ZombieCoder Test Server...")
    print("📡 Server will be available at: http://localhost:5000")
    print("📋 API Endpoints:")
    print("   - GET  /api/status")
    print("   - GET  /api/agents")
    print("   - POST /api/chat")
    print("   - POST /api/agents/chat")
    print()
    app.run(host='0.0.0.0', port=5000, debug=True) 