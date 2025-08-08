#!/usr/bin/env python3
"""
Simple ZombieCoder Server for VS Code Integration
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os
from datetime import datetime

# Import admin auth blueprint
try:
    from api.admin_auth import admin_auth
except ImportError:
    print("⚠️ Admin auth module not found, admin features disabled")

app = Flask(__name__)
CORS(app)

# Register admin auth blueprint
try:
    app.register_blueprint(admin_auth)
    print("✅ Admin auth blueprint registered")
except NameError:
    print("⚠️ Admin auth blueprint not available")

# Available agents
AGENTS = [
    {"id": "assistant", "name": "Assistant", "description": "সাধারণ সহায়ক"},
    {"id": "coder", "name": "Coder", "description": "কোডিং বিশেষজ্ঞ"},
    {"id": "reviewer", "name": "Reviewer", "description": "কোড রিভিউ"},
    {"id": "explainer", "name": "Explainer", "description": "কোড ব্যাখ্যা"},
    {"id": "fixer", "name": "Fixer", "description": "বাগ ফিক্স"},
    {"id": "creative", "name": "Creative", "description": "সৃজনশীল"},
    {"id": "business", "name": "Business", "description": "ব্যবসায়িক"},
    {"id": "learning", "name": "Learning", "description": "শিক্ষামূলক"},
    {"id": "security", "name": "Security", "description": "নিরাপত্তা"},
    {"id": "translation", "name": "Translation", "description": "অনুবাদ"}
]

def run_agent(agent_id, message, context=None):
    """Simulate agent response"""
    responses = {
        "assistant": "আমি আপনার সহায়ক। কিভাবে সাহায্য করতে পারি?",
        "coder": "কোডিং সমস্যা সমাধানে সাহায্য করছি।",
        "reviewer": "আপনার কোড রিভিউ করছি।",
        "explainer": "কোডের ব্যাখ্যা দিচ্ছি।",
        "fixer": "বাগ ফিক্স করছি।",
        "creative": "সৃজনশীল সমাধান প্রস্তাব করছি।",
        "business": "ব্যবসায়িক দৃষ্টিকোণ থেকে পরামর্শ দিচ্ছি।",
        "learning": "শিক্ষামূলক বিষয়বস্তু প্রস্তাব করছি।",
        "security": "নিরাপত্তা পরামর্শ দিচ্ছি।",
        "translation": "অনুবাদ করছি।"
    }
    
    return {
        "success": True,
        "agent_id": agent_id,
        "response": responses.get(agent_id, "প্রতিক্রিয়া"),
        "timestamp": datetime.now().isoformat(),
        "context": context or {}
    }

@app.route('/api/vscode/status', methods=['GET'])
def vscode_status():
    """Check if server is ready for VS Code integration"""
    return jsonify({
        'status': 'ready',
        'timestamp': datetime.now().isoformat(),
        'agents_count': len(AGENTS),
        'message': 'ZombieCoder server is ready for VS Code integration'
    })

@app.route('/api/vscode/agents', methods=['GET'])
def vscode_agents():
    """Get available agents"""
    return jsonify({
        'success': True,
        'agents': AGENTS,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/vscode/chat', methods=['POST'])
def vscode_chat():
    """Chat with an agent"""
    try:
        data = request.get_json()
        agent_id = data.get('agent_id', 'assistant')
        message = data.get('message', '')
        context = data.get('context', {})
        
        result = run_agent(agent_id, message, context)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/analyze', methods=['POST'])
def vscode_analyze():
    """Analyze current file"""
    try:
        data = request.get_json()
        file_path = data.get('file_path', '')
        language = data.get('language', '')
        context = data.get('context', {})
        
        result = run_agent('reviewer', f"Analyze file: {file_path}", context)
        result['analysis_type'] = 'file_analysis'
        result['file_path'] = file_path
        result['language'] = language
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/generate-docs', methods=['POST'])
def vscode_generate_docs():
    """Generate documentation"""
    try:
        data = request.get_json()
        file_path = data.get('file_path', '')
        language = data.get('language', '')
        context = data.get('context', {})
        
        result = run_agent('explainer', f"Generate docs for: {file_path}", context)
        result['docs_type'] = 'documentation'
        result['file_path'] = file_path
        result['language'] = language
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/optimize', methods=['POST'])
def vscode_optimize():
    """Optimize code"""
    try:
        data = request.get_json()
        file_path = data.get('file_path', '')
        language = data.get('language', '')
        context = data.get('context', {})
        
        result = run_agent('coder', f"Optimize code: {file_path}", context)
        result['optimization_type'] = 'code_optimization'
        result['file_path'] = file_path
        result['language'] = language
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/fix', methods=['POST'])
def vscode_fix():
    """Fix code issues"""
    try:
        data = request.get_json()
        file_path = data.get('file_path', '')
        language = data.get('language', '')
        context = data.get('context', {})
        
        result = run_agent('fixer', f"Fix code: {file_path}", context)
        result['fix_type'] = 'code_fix'
        result['file_path'] = file_path
        result['language'] = language
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/explain', methods=['POST'])
def vscode_explain():
    """Explain code"""
    try:
        data = request.get_json()
        file_path = data.get('file_path', '')
        language = data.get('language', '')
        context = data.get('context', {})
        
        result = run_agent('explainer', f"Explain code: {file_path}", context)
        result['explanation_type'] = 'code_explanation'
        result['file_path'] = file_path
        result['language'] = language
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'message': 'ZombieCoder server is running'
    })

if __name__ == '__main__':
    print("🚀 Starting ZombieCoder Simple Server...")
    print("📡 Server will run on http://localhost:5000")
    print("🔌 VS Code integration endpoints available:")
    print("   - /api/vscode/status")
    print("   - /api/vscode/agents")
    print("   - /api/vscode/chat")
    print("   - /api/vscode/analyze")
    print("   - /api/vscode/generate-docs")
    print("   - /api/vscode/optimize")
    print("   - /api/vscode/fix")
    print("   - /api/vscode/explain")
    print("🏥 Health check: /api/health")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True) 