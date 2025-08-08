#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VS Code Integration API for ZombieCoder
Provides enhanced endpoints for VS Code extension
"""

from flask import Flask, request, jsonify
import os
import sys
import json
import time
from datetime import datetime

# Add server directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from core.dispatcher import run_agent
from core.provider import get_available_providers

app = Flask(__name__)

@app.route('/api/vscode/status', methods=['GET'])
def vscode_status():
    """Check if server is ready for VS Code integration"""
    try:
        # Check if core components are available
        providers = get_available_providers()
        
        return jsonify({
            'status': 'ready',
            'timestamp': datetime.now().isoformat(),
            'providers_count': len(providers),
            'message': 'ZombieCoder server is ready for VS Code integration'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'timestamp': datetime.now().isoformat(),
            'error': str(e),
            'message': 'Server is not ready'
        }), 500

@app.route('/api/vscode/chat', methods=['POST'])
def vscode_chat():
    """Enhanced chat endpoint for VS Code"""
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        agent = data.get('agent', 'assistant')
        context = data.get('context', {})
        
        if not message:
            return jsonify({'success': False, 'error': 'No message provided'}), 400
        
        # Add context information to the message
        enhanced_message = message
        
        if context.get('file_path'):
            enhanced_message = f"File: {context['file_path']}\nLanguage: {context.get('language', 'unknown')}\n\n{message}"
        
        if context.get('workspace_path'):
            enhanced_message = f"Workspace: {context['workspace_path']}\n{enhanced_message}"
        
        # Run the agent
        response = run_agent(agent, prompt=enhanced_message, model=None)
        
        # Extract response text
        if isinstance(response, dict):
            text = response.get('result', str(response))
            agent_type = response.get('agent_type', agent)
        else:
            text = str(response)
            agent_type = agent
        
        return jsonify({
            'success': True,
            'response': text,
            'agent': agent_type,
            'timestamp': datetime.now().isoformat(),
            'context': context
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/analyze', methods=['POST'])
def vscode_analyze():
    """Analyze code file for VS Code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        file_path = data.get('file_path', 'unknown')
        language = data.get('language', 'unknown')
        agent = data.get('agent', 'reviewer')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Create analysis prompt
        analysis_prompt = f"""Please analyze this {language} code from file {file_path}:

{code}

Provide a comprehensive analysis including:
1. Code structure and organization
2. Potential improvements and optimizations
3. Best practices suggestions
4. Performance considerations
5. Security considerations
6. Code quality assessment
7. Specific recommendations for improvement

Please be detailed and provide actionable suggestions."""

        # Run analysis
        response = run_agent(agent, prompt=analysis_prompt, model=None)
        
        if isinstance(response, dict):
            analysis = response.get('result', str(response))
        else:
            analysis = str(response)
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'file_path': file_path,
            'language': language,
            'agent': agent,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/generate-docs', methods=['POST'])
def vscode_generate_docs():
    """Generate documentation for code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        file_path = data.get('file_path', 'unknown')
        language = data.get('language', 'unknown')
        agent = data.get('agent', 'coder')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Create documentation prompt
        docs_prompt = f"""Please generate comprehensive documentation for this {language} code from file {file_path}:

{code}

Include:
1. Function/class descriptions with parameters and return values
2. Usage examples
3. Dependencies and requirements
4. Installation instructions if applicable
5. API documentation if applicable
6. Configuration options
7. Troubleshooting section
8. Performance notes

Please format the documentation in Markdown."""

        # Generate documentation
        response = run_agent(agent, prompt=docs_prompt, model=None)
        
        if isinstance(response, dict):
            documentation = response.get('result', str(response))
        else:
            documentation = str(response)
        
        return jsonify({
            'success': True,
            'documentation': documentation,
            'file_path': file_path,
            'language': language,
            'agent': agent,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/optimize', methods=['POST'])
def vscode_optimize():
    """Optimize code for VS Code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        file_path = data.get('file_path', 'unknown')
        language = data.get('language', 'unknown')
        agent = data.get('agent', 'coder')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Create optimization prompt
        optimize_prompt = f"""Please optimize this {language} code from file {file_path}:

{code}

Focus on:
1. Performance improvements
2. Memory efficiency
3. Code readability and maintainability
4. Best practices for {language}
5. Modern language features
6. Error handling improvements
7. Security enhancements

Please provide the optimized code with explanations of the changes made."""

        # Optimize code
        response = run_agent(agent, prompt=optimize_prompt, model=None)
        
        if isinstance(response, dict):
            optimized_code = response.get('result', str(response))
        else:
            optimized_code = str(response)
        
        return jsonify({
            'success': True,
            'optimized_code': optimized_code,
            'file_path': file_path,
            'language': language,
            'agent': agent,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/fix', methods=['POST'])
def vscode_fix():
    """Fix code issues for VS Code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        file_path = data.get('file_path', 'unknown')
        language = data.get('language', 'unknown')
        agent = data.get('agent', 'fixer')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Create fix prompt
        fix_prompt = f"""Please fix and improve this {language} code from file {file_path}:

{code}

Please:
1. Fix any syntax errors
2. Fix logical errors
3. Improve error handling
4. Add missing imports if needed
5. Follow {language} best practices
6. Make the code more robust and maintainable

Provide only the corrected code without explanations."""

        # Fix code
        response = run_agent(agent, prompt=fix_prompt, model=None)
        
        if isinstance(response, dict):
            fixed_code = response.get('result', str(response))
        else:
            fixed_code = str(response)
        
        return jsonify({
            'success': True,
            'fixed_code': fixed_code,
            'file_path': file_path,
            'language': language,
            'agent': agent,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/explain', methods=['POST'])
def vscode_explain():
    """Explain code for VS Code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        file_path = data.get('file_path', 'unknown')
        language = data.get('language', 'unknown')
        agent = data.get('agent', 'explainer')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Create explanation prompt
        explain_prompt = f"""Please explain this {language} code from file {file_path}:

{code}

Please provide:
1. A clear and detailed explanation of what the code does
2. How each part works
3. The purpose of functions, classes, and variables
4. The flow of execution
5. Any important concepts or patterns used
6. Potential use cases

Make the explanation easy to understand for developers of all levels."""

        # Explain code
        response = run_agent(agent, prompt=explain_prompt, model=None)
        
        if isinstance(response, dict):
            explanation = response.get('result', str(response))
        else:
            explanation = str(response)
        
        return jsonify({
            'success': True,
            'explanation': explanation,
            'file_path': file_path,
            'language': language,
            'agent': agent,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/vscode/agents', methods=['GET'])
def vscode_agents():
    """Get available agents for VS Code"""
    try:
        agents = [
            {
                'id': 'assistant',
                'name': 'Assistant',
                'description': 'General purpose AI assistant',
                'capabilities': ['chat', 'explain', 'help']
            },
            {
                'id': 'coder',
                'name': 'Coder',
                'description': 'Specialized in code generation and optimization',
                'capabilities': ['generate', 'optimize', 'refactor']
            },
            {
                'id': 'reviewer',
                'name': 'Code Reviewer',
                'description': 'Expert in code analysis and review',
                'capabilities': ['analyze', 'review', 'suggest']
            },
            {
                'id': 'explainer',
                'name': 'Code Explainer',
                'description': 'Specialized in explaining code',
                'capabilities': ['explain', 'document', 'teach']
            },
            {
                'id': 'fixer',
                'name': 'Code Fixer',
                'description': 'Expert in fixing code issues',
                'capabilities': ['fix', 'debug', 'improve']
            },
            {
                'id': 'creative',
                'name': 'Creative Coder',
                'description': 'Creative solutions and innovative approaches',
                'capabilities': ['innovate', 'create', 'design']
            },
            {
                'id': 'business',
                'name': 'Business Analyst',
                'description': 'Business logic and requirements analysis',
                'capabilities': ['analyze', 'plan', 'strategy']
            },
            {
                'id': 'learning',
                'name': 'Learning Assistant',
                'description': 'Educational content and tutorials',
                'capabilities': ['teach', 'tutorial', 'guide']
            },
            {
                'id': 'security',
                'name': 'Security Expert',
                'description': 'Security analysis and best practices',
                'capabilities': ['audit', 'secure', 'protect']
            },
            {
                'id': 'translation',
                'name': 'Translator',
                'description': 'Code translation and language conversion',
                'capabilities': ['translate', 'convert', 'adapt']
            }
        ]
        
        return jsonify({
            'success': True,
            'agents': agents,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True) 