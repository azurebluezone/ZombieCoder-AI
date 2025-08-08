from flask import Flask, request, jsonify, send_file
import yaml
import json
import os
import time
import threading
from typing import Dict, Optional, List, Any
import pyttsx3
import tempfile
from gtts import gTTS
import sys
import logging
from datetime import datetime
import importlib.util

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add paths
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../agents')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../ai/utils')))

# Load tool registry
REGISTRY_PATH = os.path.join(os.path.dirname(__file__), '../config/registry.json')
try:
    with open(REGISTRY_PATH, encoding='utf-8') as f:
        TOOL_REGISTRY = json.load(f)
except FileNotFoundError:
    logger.warning(f"Tool registry not found at {REGISTRY_PATH}, creating default")
    TOOL_REGISTRY = {
        "blog_writer_bn": ["openai", "anthropic", "local"],
        "mcp": ["openai", "anthropic", "local", "groq"],
        "code_generator": ["openai", "anthropic", "local"],
        "code_reviewer": ["openai", "anthropic", "local"],
        "code_explainer": ["openai", "anthropic", "local"],
        "code_fixer": ["openai", "anthropic", "local"],
        "creative_coder": ["openai", "anthropic", "local"],
        "business_analyst": ["openai", "anthropic", "local"],
        "learning_assistant": ["openai", "anthropic", "local"],
        "security_expert": ["openai", "anthropic", "local"],
        "translator": ["openai", "anthropic", "local"]
    }

# Provider loader
PROVIDERS_BASE = os.path.join(os.path.dirname(__file__), '../config/providers')

# Initialize Flask app
app = Flask(__name__)
from flask_cors import CORS
CORS(app)

def load_provider_module(provider_id: str):
    """Load provider module dynamically"""
    try:
        provider_dir = os.path.join(PROVIDERS_BASE, provider_id)
        provider_py = os.path.join(provider_dir, 'provider.py')
        
        if not os.path.exists(provider_py):
            raise ImportError(f"Provider module not found: {provider_py}")
            
        spec = importlib.util.spec_from_file_location(f"provider_{provider_id}", provider_py)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    except Exception as e:
        logger.error(f"Failed to load provider {provider_id}: {e}")
        return None

def run_tool_with_fallback(tool_name: str, input_text: str) -> Dict[str, Any]:
    """Run tool with fallback providers"""
    providers = TOOL_REGISTRY.get(tool_name, [])
    
    for provider_id in providers:
        try:
            provider_module = load_provider_module(provider_id)
            if provider_module and hasattr(provider_module, 'process'):
                result = provider_module.process(input_text)
                logger.info(f"✅ Tool {tool_name} executed with provider {provider_id}")
                return {
                    "success": True,
                    "result": result,
                    "provider": provider_id,
                    "tool": tool_name
                }
        except Exception as e:
            logger.warning(f"⚠️ Provider {provider_id} failed for tool {tool_name}: {e}")
            continue
    
    logger.error(f"❌ All providers failed for tool {tool_name}")
    return {
        "success": False,
        "error": f"All providers failed for tool {tool_name}",
        "tool": tool_name
    }

def run_agent(task_type: str, **kwargs) -> Dict[str, Any]:
    """Run agent with enhanced error handling and memory"""
    try:
        # Import agent memory
        from agent_memory import get_agent_memory_instance
        memory = get_agent_memory_instance()
        
        # Get agent context
        agent_context = memory.get_recent_conversations(task_type, 3)
        context_text = ""
        for conv in agent_context:
            context_text += f"User: {conv['user_message']}\nAgent: {conv['agent_response']}\n"
        
        # Add context to input
        if context_text:
            if 'input_text' in kwargs:
                kwargs['input_text'] = f"Previous context:\n{context_text}\n\nCurrent request: {kwargs['input_text']}"
            elif 'message' in kwargs:
                kwargs['message'] = f"Previous context:\n{context_text}\n\nCurrent request: {kwargs['message']}"
        prompt = kwargs.get('prompt', '')
        msg = prompt.lower()
        
        # Contextual answer for Laravel/Spatie permission error
        if any(word in msg for word in ["spatie", "permission", "role", "unauthorizedexception", "user does not have the right roles"]):
            return {
                "success": True,
                "result": (
                    "আপনার error: 'User does not have the right roles...' মানে ইউজারের কাছে প্রয়োজনীয় role/permission নেই। "
                    "সমাধান:\n"
                    "১. ইউজারকে প্রয়োজনীয় role/permission অ্যাসাইন করুন (assignRole/givePermissionTo)।\n"
                    "২. কোডে role/permission চেক করুন (hasRole/can)।\n"
                    "৩. ডাটাবেস ও config/permission.php ফাইল চেক করুন।\n"
                    "৪. Seeder দিয়ে role/permission তৈরি করুন।\n"
                    "আরো নির্দিষ্ট error বা কোড দিলে আরও বিস্তারিত সাহায্য করতে পারব।"
                ),
                "agent_type": "mcp-contextual"
            }
        
        # Handle specific agent types
        if task_type == "blog_writer_bn":
            try:
                from blog_writer_bn import generate_blog
                reply = generate_blog(prompt)
                return {
                    "success": True,
                    "result": reply['result'],
                    "agent_type": "blog_writer_bn"
                }
            except ImportError:
                return run_tool_with_fallback("blog_writer_bn", prompt)
        
        elif task_type == "mcp":
            # Enhanced MCP agent with better context handling
            return run_tool_with_fallback("mcp", prompt)
        
        elif task_type == "code_generator":
            return run_tool_with_fallback("code_generator", prompt)
        
        elif task_type == "code_reviewer":
            return run_tool_with_fallback("code_reviewer", prompt)
        
        elif task_type == "code_explainer":
            return run_tool_with_fallback("code_explainer", prompt)
        
        elif task_type == "code_fixer":
            return run_tool_with_fallback("code_fixer", prompt)
        
        elif task_type == "creative_coder":
            return run_tool_with_fallback("creative_coder", prompt)
        
        elif task_type == "business_analyst":
            return run_tool_with_fallback("business_analyst", prompt)
        
        elif task_type == "learning_assistant":
            return run_tool_with_fallback("learning_assistant", prompt)
        
        elif task_type == "security_expert":
            return run_tool_with_fallback("security_expert", prompt)
        
        elif task_type == "translator":
            return run_tool_with_fallback("translator", prompt)
        
        else:
            # Fallback to agent selection
            try:
                from ai.agents.registry import AgentRegistry
                registry = AgentRegistry()
                
                # Find best matching agent
                if any(word in prompt.lower() for word in ["code", "programming", "development"]):
                    return run_tool_with_fallback("code_generator", prompt)
                elif any(word in prompt.lower() for word in ["review", "analyze", "check"]):
                    return run_tool_with_fallback("code_reviewer", prompt)
                elif any(word in prompt.lower() for word in ["explain", "understand", "what"]):
                    return run_tool_with_fallback("code_explainer", prompt)
                elif any(word in prompt.lower() for word in ["fix", "error", "bug", "problem"]):
                    return run_tool_with_fallback("code_fixer", prompt)
                elif any(word in prompt.lower() for word in ["creative", "innovative", "new"]):
                    return run_tool_with_fallback("creative_coder", prompt)
                elif any(word in prompt.lower() for word in ["business", "requirement", "analysis"]):
                    return run_tool_with_fallback("business_analyst", prompt)
                elif any(word in prompt.lower() for word in ["learn", "tutorial", "education"]):
                    return run_tool_with_fallback("learning_assistant", prompt)
                elif any(word in prompt.lower() for word in ["security", "vulnerability", "secure"]):
                    return run_tool_with_fallback("security_expert", prompt)
                elif any(word in prompt.lower() for word in ["translate", "convert", "language"]):
                    return run_tool_with_fallback("translator", prompt)
                else:
                    return run_tool_with_fallback("mcp", prompt)
                    
            except ImportError:
                logger.warning("Agent registry not available, using fallback")
                return run_tool_with_fallback("mcp", prompt)
                
    except Exception as e:
        logger.error(f"❌ Error running agent {task_type}: {e}")
        return {
            "success": False,
            "error": str(e),
            "agent_type": task_type
        }

# Flask app for MCP dispatcher
app = Flask(__name__)

@app.route('/api/mcp/dispatch', methods=['POST'])
def dispatch_request():
    """Enhanced dispatch endpoint"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({
                "success": False,
                "error": "No data provided"
            }), 400
        
        agent_name = data.get("agent_type") or data.get("agent")
        text = data.get("prompt") or data.get("text")
        
        if not agent_name or not text:
            return jsonify({
                "success": False,
                "error": "Missing agent_type/agent or prompt/text"
            }), 400
        
        start_time = time.time()
        
        # Run the agent
        result = run_agent(agent_name, prompt=text)
        
        # Calculate latency
        latency = (time.time() - start_time) * 1000
        
        # Add latency to result
        result["latency_ms"] = round(latency, 2)
        result["timestamp"] = datetime.now().isoformat()
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"❌ Dispatch error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/mcp/agents', methods=['GET'])
def get_available_agents():
    """Get list of available agents"""
    try:
        agents = [
            {
                "id": "assistant",
                "name": "AI Assistant",
                "description": "General purpose AI assistant",
                "type": "general"
            },
            {
                "id": "coder",
                "name": "Code Generator",
                "description": "Specialized in code generation",
                "type": "code"
            },
            {
                "id": "reviewer",
                "name": "Code Reviewer",
                "description": "Expert in code analysis and review",
                "type": "code"
            },
            {
                "id": "explainer",
                "name": "Code Explainer",
                "description": "Specialized in explaining code",
                "type": "code"
            },
            {
                "id": "fixer",
                "name": "Code Fixer",
                "description": "Expert in fixing code issues",
                "type": "code"
            },
            {
                "id": "creative",
                "name": "Creative Coder",
                "description": "Creative solutions and innovative approaches",
                "type": "code"
            },
            {
                "id": "business",
                "name": "Business Analyst",
                "description": "Business logic and requirements analysis",
                "type": "business"
            },
            {
                "id": "learning",
                "name": "Learning Assistant",
                "description": "Educational content and tutorials",
                "type": "education"
            },
            {
                "id": "security",
                "name": "Security Expert",
                "description": "Security analysis and best practices",
                "type": "security"
            },
            {
                "id": "translator",
                "name": "Translator",
                "description": "Code translation and language conversion",
                "type": "translation"
            }
        ]
        
        return jsonify({
            "success": True,
            "agents": agents
        })
        
    except Exception as e:
        logger.error(f"❌ Error getting agents: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/mcp/providers', methods=['GET'])
def get_available_providers():
    """Get list of available providers"""
    try:
        providers = [
            {
                "id": "openai",
                "name": "OpenAI",
                "type": "cloud",
                "models": ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"]
            },
            {
                "id": "anthropic",
                "name": "Anthropic",
                "type": "cloud",
                "models": ["claude-3-sonnet", "claude-3-opus", "claude-3-haiku"]
            },
            {
                "id": "local",
                "name": "Local Models",
                "type": "local",
                "models": ["llama2", "mistral", "codellama"]
            },
            {
                "id": "groq",
                "name": "Groq",
                "type": "cloud",
                "models": ["llama2-70b-4096", "mixtral-8x7b-32768"]
            }
        ]
        
        return jsonify({
            "success": True,
            "providers": providers
        })
        
    except Exception as e:
        logger.error(f"❌ Error getting providers: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/mcp/status', methods=['GET'])
def get_dispatcher_status():
    """Get dispatcher status"""
    try:
        status = {
            "status": "running",
            "timestamp": datetime.now().isoformat(),
            "agents_available": len(TOOL_REGISTRY),
            "providers_configured": len(set([p for providers in TOOL_REGISTRY.values() for p in providers])),
            "uptime": "active"
        }
        
        return jsonify({
            "success": True,
            "data": status
        })
        
    except Exception as e:
        logger.error(f"❌ Error getting status: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == '__main__':
    logger.info("🚀 Starting MCP Dispatcher...")
    app.run(host='0.0.0.0', port=5001, debug=True) 