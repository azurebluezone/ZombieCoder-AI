#!/usr/bin/env python3
"""
🔌 ZombieCoder Extension API
============================
API endpoints for VS Code extension integration
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import json
import os
import sys
from datetime import datetime
import logging

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from providers.provider_manager import ProviderManager
from core.agent_executor import AgentExecutor

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize components
provider_manager = ProviderManager()
agent_executor = AgentExecutor()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        return jsonify({
            'success': True,
            'message': 'ZombieCoder Extension API is running',
            'timestamp': datetime.now().isoformat(),
            'version': '1.0.0'
        })
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return jsonify({
            'success': False,
            'message': f'Health check failed: {str(e)}'
        }), 500

@app.route('/api/vscode/chat', methods=['POST'])
def vscode_chat():
    """Handle VS Code extension chat requests"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        agent_type = data.get('agent', 'code_generator')
        prefer_free = data.get('prefer_free', True)
        
        if not message:
            return jsonify({
                'success': False,
                'message': 'No message provided'
            }), 400
        
        logger.info(f"VS Code chat request: {message[:100]}...")
        
        # Get available providers
        providers = provider_manager.get_available_providers()
        
        if not providers:
            return jsonify({
                'success': False,
                'message': 'No AI providers available. Please check your configuration.'
            }), 503
        
        # Try to get response from providers
        response = None
        used_provider = None
        
        for provider in providers:
            try:
                if prefer_free and not provider.get('is_free', False):
                    continue
                    
                response = agent_executor.execute_agent(
                    agent_type=agent_type,
                    message=message,
                    provider_name=provider['name']
                )
                
                if response and response.get('success'):
                    used_provider = provider['name']
                    break
                    
            except Exception as e:
                logger.warning(f"Provider {provider['name']} failed: {e}")
                continue
        
        if response and response.get('success'):
            return jsonify({
                'success': True,
                'message': response.get('response', 'No response generated'),
                'provider': used_provider,
                'data': response
            })
        else:
            return jsonify({
                'success': False,
                'message': 'All providers failed to generate response. Please try again.',
                'provider': 'none'
            }), 503
            
    except Exception as e:
        logger.error(f"VS Code chat error: {e}")
        return jsonify({
            'success': False,
            'message': f'Internal server error: {str(e)}'
        }), 500

@app.route('/api/vscode/code', methods=['POST'])
def vscode_code_generation():
    """Handle VS Code extension code generation requests"""
    try:
        data = request.get_json()
        prompt = data.get('prompt', '')
        language = data.get('language', 'python')
        context = data.get('context', '')
        
        if not prompt:
            return jsonify({
                'success': False,
                'message': 'No prompt provided'
            }), 400
        
        logger.info(f"VS Code code generation request: {prompt[:100]}...")
        
        # Format the prompt for code generation
        formatted_prompt = f"""
Generate code for the following request:
Language: {language}
Context: {context}
Request: {prompt}

Please provide:
1. The complete code
2. Brief explanation
3. Usage instructions
"""
        
        # Get response from code generation agent
        response = agent_executor.execute_agent(
            agent_type='code_generator',
            message=formatted_prompt,
            provider_name='local'  # Prefer local provider for code generation
        )
        
        if response and response.get('success'):
            return jsonify({
                'success': True,
                'message': response.get('response', 'No code generated'),
                'provider': response.get('provider', 'local'),
                'data': response
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to generate code. Please try again.'
            }), 503
            
    except Exception as e:
        logger.error(f"VS Code code generation error: {e}")
        return jsonify({
            'success': False,
            'message': f'Internal server error: {str(e)}'
        }), 500

@app.route('/api/vscode/voice', methods=['POST'])
def vscode_voice():
    """Handle VS Code extension voice requests"""
    try:
        data = request.get_json()
        audio_data = data.get('audio', '')
        action = data.get('action', 'transcribe')  # transcribe, tts, etc.
        
        if not audio_data:
            return jsonify({
                'success': False,
                'message': 'No audio data provided'
            }), 400
        
        logger.info(f"VS Code voice request: {action}")
        
        # Forward to voice server
        voice_server_url = "http://localhost:5001/api/voice"
        
        try:
            voice_response = requests.post(voice_server_url, json={
                'audio': audio_data,
                'action': action
            }, timeout=30)
            
            if voice_response.status_code == 200:
                voice_data = voice_response.json()
                return jsonify({
                    'success': True,
                    'message': voice_data.get('message', 'Voice processing completed'),
                    'provider': 'voice_server',
                    'data': voice_data
                })
            else:
                return jsonify({
                    'success': False,
                    'message': f'Voice server error: {voice_response.status_code}'
                }), 503
                
        except requests.exceptions.RequestException as e:
            return jsonify({
                'success': False,
                'message': f'Voice server not available: {str(e)}'
            }), 503
            
    except Exception as e:
        logger.error(f"VS Code voice error: {e}")
        return jsonify({
            'success': False,
            'message': f'Internal server error: {str(e)}'
        }), 500

@app.route('/api/providers/status', methods=['GET'])
def providers_status():
    """Get provider status for extension"""
    try:
        providers = provider_manager.get_available_providers()
        active_providers = [p for p in providers if p.get('is_active', False)]
        
        return jsonify({
            'success': True,
            'data': {
                'providers': providers,
                'active_providers': len(active_providers),
                'total_providers': len(providers)
            }
        })
    except Exception as e:
        logger.error(f"Provider status error: {e}")
        return jsonify({
            'success': False,
            'message': f'Failed to get provider status: {str(e)}'
        }), 500

@app.route('/api/extension/config', methods=['GET'])
def extension_config():
    """Get extension configuration"""
    try:
        config = {
            'api_url': 'http://localhost:5000',
            'voice_url': 'http://localhost:5001',
            'admin_url': 'http://localhost:3000',
            'features': {
                'chat': True,
                'code_generation': True,
                'voice': True,
                'local_ai': True
            },
            'providers': provider_manager.get_available_providers()
        }
        
        return jsonify({
            'success': True,
            'data': config
        })
    except Exception as e:
        logger.error(f"Extension config error: {e}")
        return jsonify({
            'success': False,
            'message': f'Failed to get config: {str(e)}'
        }), 500

if __name__ == '__main__':
    logger.info("Starting ZombieCoder Extension API...")
    app.run(host='0.0.0.0', port=5000, debug=True)
