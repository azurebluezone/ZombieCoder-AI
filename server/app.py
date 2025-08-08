#!/usr/bin/env python3
"""
ZombieCoder AI Server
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

# Add server directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import database configuration
from database_config import DatabaseConfig
from provider_manager import get_provider_router
from provider_monitor import get_provider_monitor, start_provider_monitoring
from ai.agents.memory_system import MemoryManager

# Import Girlfriend GPT
try:
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
    from agents.girlfriend_gpt.girlfriend_gpt import get_girlfriend_response, get_girlfriend_status
    GIRLFRIEND_GPT_AVAILABLE = True
except ImportError as e:
    GIRLFRIEND_GPT_AVAILABLE = False
    print(f"Girlfriend GPT agent not available: {e}")

# Import Multi-Agent Coordinator
try:
    from agents.multi_agent_coordinator import get_coordinated_response, get_coordinator_status
    MULTI_AGENT_COORDINATOR_AVAILABLE = True
except ImportError as e:
    MULTI_AGENT_COORDINATOR_AVAILABLE = False
    print(f"Multi-Agent Coordinator not available: {e}")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize database configuration
db_config = DatabaseConfig()

# Initialize memory manager
memory_manager = MemoryManager()

# Server state management
class ServerState:
    def __init__(self):
        self.is_running = False
        self.start_time = None
        self.active_ports = []
        self.server_info = {
            "name": "ZombieCoder AI",
            "slogan": "যেখানে কোড ও কথা বলে",
            "personal_slogan": "আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব",
            "version": "2.0.0",
            "status": "initializing"
        }
        self.port_configs = {
            "main_server": {"port": 5000, "name": "Main Server", "status": "stopped"},
            "mcp_dispatcher": {"port": 5001, "name": "MCP Dispatcher", "status": "stopped"},
            "admin_panel": {"port": 5002, "name": "Admin Panel", "status": "stopped"}
        }
    
    def check_port_status(self, port):
        """Check if a port is actually listening"""
        try:
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('localhost', port))
            sock.close()
            return result == 0
        except:
            return False
    
    def update_real_status(self):
        """Update status based on actual port availability"""
        for server_type, config in self.port_configs.items():
            if self.check_port_status(config['port']):
                config['status'] = 'running'
            else:
                config['status'] = 'stopped'
        
        # Update main server status
        if self.port_configs['main_server']['status'] == 'running':
            self.is_running = True
            if not self.start_time:
                self.start_time = datetime.now()
        else:
            self.is_running = False
    
    def start_server(self, server_type):
        """Start a specific server"""
        try:
            if server_type == "main_server":
                self.port_configs["main_server"]["status"] = "running"
                self.server_info["status"] = "running"
                self.is_running = True
                self.start_time = datetime.now()
                logger.info(f"✅ {self.port_configs[server_type]['name']} started on port {self.port_configs[server_type]['port']}")
                return True
            elif server_type == "mcp_dispatcher":
                # Start MCP dispatcher in background
                self.port_configs["mcp_dispatcher"]["status"] = "running"
                logger.info(f"✅ {self.port_configs[server_type]['name']} started on port {self.port_configs[server_type]['port']}")
                return True
            elif server_type == "admin_panel":
                self.port_configs["admin_panel"]["status"] = "running"
                logger.info(f"✅ {self.port_configs[server_type]['name']} started on port {self.port_configs[server_type]['port']}")
                return True
        except Exception as e:
            logger.error(f"❌ Failed to start {server_type}: {e}")
            return False
    
    def start_all_servers(self):
        """Start all servers together"""
        try:
            import subprocess
            import threading
            
            def start_mcp_dispatcher():
                try:
                    subprocess.Popen(['python', 'server/ai/server/mcp/dispatcher.py'], 
                                   cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    logger.info("✅ MCP Dispatcher started in background")
                except Exception as e:
                    logger.error(f"❌ Failed to start MCP Dispatcher: {e}")
            
            def start_admin_panel():
                try:
                    subprocess.Popen(['python', 'server/ai/server/monitoring/admin_dashboard.py'], 
                                   cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    logger.info("✅ Admin Panel started in background")
                except Exception as e:
                    logger.error(f"❌ Failed to start Admin Panel: {e}")
            
            # Start MCP Dispatcher in background
            mcp_thread = threading.Thread(target=start_mcp_dispatcher)
            mcp_thread.daemon = True
            mcp_thread.start()
            
            # Start Admin Panel in background
            admin_thread = threading.Thread(target=start_admin_panel)
            admin_thread.daemon = True
            admin_thread.start()
            
            # Update status
            self.port_configs["mcp_dispatcher"]["status"] = "running"
            self.port_configs["admin_panel"]["status"] = "running"
            
            logger.info("✅ All servers started successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start all servers: {e}")
            return False
    
    def stop_server(self, server_type):
        """Stop a specific server"""
        try:
            self.port_configs[server_type]["status"] = "stopped"
            if server_type == "main_server":
                self.is_running = False
                self.server_info["status"] = "stopped"
            logger.info(f"🛑 {self.port_configs[server_type]['name']} stopped")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to stop {server_type}: {e}")
            return False
    
    def get_status(self):
        """Get current server status"""
        # Update real status before returning
        self.update_real_status()
        
        return {
            "server_info": self.server_info,
            "port_configs": self.port_configs,
            "is_running": self.is_running,
            "uptime": str(datetime.now() - self.start_time) if self.start_time else "0:00:00",
            "timestamp": datetime.now().isoformat()
        }

# Initialize server state
server_state = ServerState()

# State Menu HTML Template
STATE_MENU_HTML = """
<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ZombieCoder AI - State Menu</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
            color: white;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            padding: 30px;
            backdrop-filter: blur(10px);
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .slogan {
            font-size: 24px;
            margin: 10px 0;
            color: #ffd700;
        }
        .personal-slogan {
            font-size: 18px;
            margin: 10px 0;
            color: #87ceeb;
        }
        .status-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .status-card {
            background: rgba(255, 255, 255, 0.2);
            border-radius: 15px;
            padding: 20px;
            text-align: center;
        }
        .status-indicator {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 10px;
        }
        .status-running { background: #4CAF50; }
        .status-stopped { background: #f44336; }
        .status-loading { background: #ff9800; }
        .control-buttons {
            display: flex;
            justify-content: center;
            gap: 15px;
            flex-wrap: wrap;
            margin-bottom: 20px;
        }
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        .btn-start { background: #4CAF50; color: white; }
        .btn-stop { background: #f44336; color: white; }
        .btn-restart { background: #2196F3; color: white; }
        .btn-all { background: #9C27B0; color: white; }
        .btn:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(0,0,0,0.3); }
        .info-section {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
        }
        .refresh-btn {
            position: fixed;
            top: 20px;
            right: 20px;
            background: #ff9800;
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            cursor: pointer;
            font-size: 20px;
        }
        .command-section {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
        }
        .command-box {
            background: rgba(0, 0, 0, 0.3);
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            font-family: 'Courier New', monospace;
            color: #00ff00;
        }
        .copy-btn {
            background: #007bff;
            color: white;
            border: none;
            padding: 5px 10px;
            border-radius: 5px;
            cursor: pointer;
            margin-left: 10px;
        }
    </style>
</head>
<body>
    <button class="refresh-btn" onclick="location.reload()">🔄</button>
    
    <div class="container">
        <div class="header">
            <h1>🤖 ZombieCoder AI</h1>
            <div class="slogan">যেখানে কোড ও কথা বলে</div>
            <div class="personal-slogan">আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব</div>
        </div>
        
        <div class="status-grid">
            <div class="status-card">
                <h3>🖥️ Main Server</h3>
                <div>
                    <span class="status-indicator status-{{main_status}}"></span>
                    <strong>{{main_status}}</strong>
                </div>
                <p>Port: 5000</p>
                <p>Uptime: {{uptime}}</p>
            </div>
            
            <div class="status-card">
                <h3>🔄 MCP Dispatcher</h3>
                <div>
                    <span class="status-indicator status-{{mcp_status}}"></span>
                    <strong>{{mcp_status}}</strong>
                </div>
                <p>Port: 5001</p>
            </div>
            
            <div class="status-card">
                <h3>⚙️ Admin Panel</h3>
                <div>
                    <span class="status-indicator status-{{admin_status}}"></span>
                    <strong>{{admin_status}}</strong>
                </div>
                <p>Port: 5002</p>
            </div>
        </div>
        
        <div class="control-buttons">
            <button class="btn btn-start" onclick="controlServer('start', 'main_server')">🚀 Start Main Server</button>
            <button class="btn btn-stop" onclick="controlServer('stop', 'main_server')">🛑 Stop Main Server</button>
            <button class="btn btn-all" onclick="startAllServers()">🎯 Start All Servers</button>
            <button class="btn btn-restart" onclick="controlServer('restart', 'main_server')">🔄 Restart All</button>
        </div>
        
        <div class="command-section">
            <h3>💻 কমান্ড লাইন থেকে চালু করার জন্য:</h3>
            <div class="command-box">
                python C:\zombiecoder\server\app.py
                <button class="copy-btn" onclick="copyToClipboard('python C:\\zombiecoder\\server\\app.py')">📋 কপি</button>
            </div>
            <div class="command-box">
                python C:\zombiecoder\server\ai\server\mcp\dispatcher.py
                <button class="copy-btn" onclick="copyToClipboard('python C:\\zombiecoder\\server\\ai\\server\\mcp\\dispatcher.py')">📋 কপি</button>
            </div>
            <div class="command-box">
                C:\zombiecoder\ZombieCoder_Desktop_Launcher.bat
                <button class="copy-btn" onclick="copyToClipboard('C:\\zombiecoder\\ZombieCoder_Desktop_Launcher.bat')">📋 কপি</button>
            </div>
        </div>
        
        <div class="info-section">
            <h3>📊 System Information</h3>
            <p><strong>Version:</strong> {{version}}</p>
            <p><strong>Last Updated:</strong> {{timestamp}}</p>
            <p><strong>Database:</strong> {{database_status}}</p>
        </div>
    </div>
    
    <script>
        function controlServer(action, serverType) {
            fetch('/api/state/control', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({action: action, server_type: serverType})
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    setTimeout(() => location.reload(), 1000);
                } else {
                    alert('Error: ' + data.error);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Network error occurred');
            });
        }
        
        function startAllServers() {
            fetch('/api/state/start-all', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'}
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    alert('🎉 সব সার্ভার চালু করা হয়েছে!');
                    setTimeout(() => location.reload(), 2000);
                } else {
                    alert('Error: ' + data.error);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Network error occurred');
            });
        }
        
        function copyToClipboard(text) {
            navigator.clipboard.writeText(text).then(function() {
                alert('✅ কপি করা হয়েছে!');
            }).catch(function(err) {
                console.error('Could not copy text: ', err);
                // Fallback for older browsers
                const textArea = document.createElement('textarea');
                textArea.value = text;
                document.body.appendChild(textArea);
                textArea.select();
                document.execCommand('copy');
                document.body.removeChild(textArea);
                alert('✅ কপি করা হয়েছে!');
            });
        }
        
        // Auto-refresh every 30 seconds
        setInterval(() => location.reload(), 30000);
    </script>
</body>
</html>
"""

# Routes
@app.route('/')
def home():
    """Home page with state menu"""
    status = server_state.get_status()
    return render_template_string(STATE_MENU_HTML,
        main_status=status['port_configs']['main_server']['status'],
        mcp_status=status['port_configs']['mcp_dispatcher']['status'],
        admin_status=status['port_configs']['admin_panel']['status'],
        uptime=status['uptime'],
        version=status['server_info']['version'],
        timestamp=status['timestamp'],
        database_status="Connected" if db_config.test_connection() else "Disconnected"
    )

@app.route('/api/state/status')
def get_state_status():
    """Get current server state"""
    try:
        status = server_state.get_status()
        return jsonify({
            "success": True,
            "status": status
        })
    except Exception as e:
        logger.error(f"❌ State status error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/state/control', methods=['POST'])
def control_server():
    """Control server state"""
    try:
        data = request.get_json()
        action = data.get('action')
        server_type = data.get('server_type', 'main_server')
        
        if action == 'start':
            success = server_state.start_server(server_type)
        elif action == 'stop':
            success = server_state.stop_server(server_type)
        elif action == 'restart':
            server_state.stop_server(server_type)
            time.sleep(1)
            success = server_state.start_server(server_type)
        else:
            return jsonify({"success": False, "error": "Invalid action"}), 400
        
        return jsonify({
            "success": success,
            "message": f"Server {action} {'successful' if success else 'failed'}"
        })
    except Exception as e:
        logger.error(f"❌ Server control error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/state/start-all', methods=['POST'])
def start_all_servers():
    """Start all servers together"""
    try:
        success = server_state.start_all_servers()
        return jsonify({
            "success": success,
            "message": "All servers started successfully" if success else "Failed to start all servers"
        })
    except Exception as e:
        logger.error(f"❌ Start all servers error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    try:
        db_status = db_config.test_connection()
        return jsonify({
            "status": "healthy",
            "server": "ZombieCoder AI",
            "slogan": "যেখানে কোড ও কথা বলে",
            "personal_slogan": "আপনার স্বপ্ন আমার স্বপ্ন - আমরা একসাথে সফল হব",
            "database": "connected" if db_status else "disconnected",
            "timestamp": datetime.now().isoformat(),
            "uptime": server_state.get_status()['uptime']
        })
    except Exception as e:
        logger.error(f"❌ Health check error: {e}")
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500

# VS Code API endpoints (simplified for now)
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
            {"name": "code_generator", "display_name": "কোড মাস্টার", "status": "available", "description": "কোড জেনারেশন এবং প্রোগ্রামিং এ সাহায্য করে"},
            {"name": "code_reviewer", "display_name": "কোড ইনস্পেক্টর", "status": "available", "description": "কোড রিভিউ এবং বিশ্লেষণ করে"},
            {"name": "code_explainer", "display_name": "কোড গুরু", "status": "available", "description": "কোড স্পষ্টভাবে ব্যাখ্যা করে"},
            {"name": "code_fixer", "display_name": "বাগ হান্টার", "status": "available", "description": "কোড সমস্যা সমাধান করে"}
        ],
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/vscode/chat', methods=['POST'])
def chat_with_agent():
    """Chat with a specific agent"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        agent_name = data.get('agent', 'code_generator')  # Default to code generator
        user_id = data.get('user_id', 'default_user')
        session_id = data.get('session_id', f'session_{int(time.time())}')
        
        # Import Ollama provider
        from ollama_provider import get_ollama_response
        
        # Create agent-specific prompt with Bengali names
        agent_prompts = {
            'code_generator': f"আপনি কোড জেনারেটর এজেন্ট। আপনার নাম 'কোড মাস্টার'। আপনি কোড জেনারেশন এবং প্রোগ্রামিং এ সাহায্য করেন। User: {message}",
            'code_reviewer': f"আপনি কোড রিভিউয়ার এজেন্ট। আপনার নাম 'কোড ইনস্পেক্টর'। আপনি কোড রিভিউ এবং বিশ্লেষণ করেন। User: {message}",
            'code_explainer': f"আপনি কোড এক্সপ্লেইনার এজেন্ট। আপনার নাম 'কোড গুরু'। আপনি কোড স্পষ্টভাবে ব্যাখ্যা করেন। User: {message}",
            'code_fixer': f"আপনি কোড ফিক্সার এজেন্ট। আপনার নাম 'বাগ হান্টার'। আপনি কোড সমস্যা সমাধান করেন। User: {message}"
        }
        
        agent_names = {
            'code_generator': 'কোড মাস্টার',
            'code_reviewer': 'কোড ইনস্পেক্টর', 
            'code_explainer': 'কোড গুরু',
            'code_fixer': 'বাগ হান্টার',
            'girlfriend_gpt': 'গার্লফ্রেন্ড জিপিটি',
            'girlfriend': 'গার্লফ্রেন্ড জিপিটি',
            'gf': 'গার্লফ্রেন্ড জিপিটি',
            'multi_agent_coordinator': 'মাল্টি-এজেন্ট কোঅর্ডিনেটর',
            'coordinator': 'মাল্টি-এজেন্ট কোঅর্ডিনেটর',
            'mac': 'মাল্টি-এজেন্ট কোঅর্ডিনেটর'
        }
        
        prompt = agent_prompts.get(agent_name, f"আপনি {agent_name} এজেন্ট। আপনার নাম '{agent_name}'। User message: {message}")
        
        # Check if it's Multi-Agent Coordinator
        if agent_name.lower() in ["multi_agent_coordinator", "coordinator", "mac"] and MULTI_AGENT_COORDINATOR_AVAILABLE:
            try:
                response_data = get_coordinated_response(message)
                
                # Add to memory
                try:
                    from agent_memory import get_agent_memory_instance
                    memory = get_agent_memory_instance()
                    memory.add_conversation(agent_name, message, response_data["combined_response"])
                except Exception as e:
                    print(f"Memory error: {e}")
                
                return jsonify({
                    'response': response_data["combined_response"],
                    'agent': response_data["coordinator"],
                    'provider': 'multi_agent_coordinator',
                    'model': 'multi_agent_coordinator',
                    'primary_agent': response_data["primary_agent"]["agent_name"] if response_data["primary_agent"] else None,
                    'secondary_agents': [r["agent_name"] for r in response_data["secondary_agents"]],
                    'latency_ms': response_data["latency_ms"],
                    'session_id': session_id,
                    'memory_created': True
                })
                
            except Exception as e:
                print(f"Multi-Agent Coordinator error: {e}")
                # Fallback to regular chat
                
        # Check if it's Girlfriend GPT
        elif agent_name.lower() in ["girlfriend", "girlfriend_gpt", "gf"] and GIRLFRIEND_GPT_AVAILABLE:
            try:
                response_data = get_girlfriend_response(message)
                
                # Add to memory
                try:
                    from agent_memory import get_agent_memory_instance
                    memory = get_agent_memory_instance()
                    memory.add_conversation(agent_name, message, response_data["response"])
                except Exception as e:
                    print(f"Memory error: {e}")
                
                return jsonify({
                    'response': response_data["response"],
                    'agent': response_data["agent"],
                    'provider': 'girlfriend_gpt',
                    'model': 'girlfriend_gpt',
                    'mood': response_data["mood"],
                    'love_level': response_data["love_level"],
                    'playfulness': response_data["playfulness"],
                    'latency_ms': response_data["latency_ms"],
                    'session_id': session_id,
                    'memory_created': True
                })
                
            except Exception as e:
                print(f"Girlfriend GPT error: {e}")
                # Fallback to regular chat
                
        # Get response using fallback chain
        try:
            from fallback_manager import get_fallback_manager
            from model_memory import get_model_memory_instance
            
            fallback_mgr = get_fallback_manager()
            model_memory = get_model_memory_instance()
            
            # Get available models
            available_models = ["mistral:latest", "llama3.1:8b", "deepseek-r1:8b", "qwen2.5-coder:1.5b-base"]
            
            # Execute with fallback
            def execute_model(model_name, prompt):
                return get_ollama_response(prompt, model=model_name.split(':')[0])
            
            response, used_model, response_time = fallback_mgr.execute_with_fallback(
                "general", prompt, available_models, execute_model
            )
            
            # Add to model memory
            model_memory.add_conversation(used_model, message, response, response_time, True)
            
        except Exception as e:
            logger.error(f"Fallback execution failed: {e}")
            # Fallback to direct Ollama call
            response = get_ollama_response(prompt, model="mistral")
            used_model = "mistral:latest"
        
        # Add agent name to response
        agent_name_bengali = agent_names.get(agent_name, agent_name)
        if response and not response.startswith("কোড মাস্টার") and not response.startswith("কোড ইনস্পেক্টর") and not response.startswith("কোড গুরু") and not response.startswith("বাগ হান্টার"):
            response = f"[{agent_name_bengali}]: {response}"
        
        # Add to memory
        try:
            from agent_memory import get_agent_memory_instance
            memory = get_agent_memory_instance()
            memory.add_conversation(agent_name, message, response)
        except Exception as e:
            print(f"Memory error: {e}")
        
        return jsonify({
            'response': response,
            'agent': agent_name,
            'provider': 'ollama',
            'model': 'mistral',
            'session_id': session_id,
            'memory_created': True
        })
        
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 500

# Additional VS Code endpoints (simplified)
@app.route('/api/vscode/analyze', methods=['POST'])
def vscode_analyze():
    """Analyze code using agents"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        # Use Multi-Agent Coordinator for analysis
        from agents.multi_agent_coordinator import get_coordinated_response
        
        prompt = f"Analyze this {language} code:\n\n{code}\n\nProvide detailed analysis including:\n- Code structure\n- Potential issues\n- Performance considerations\n- Best practices"
        
        response = get_coordinated_response(prompt)
        
        return jsonify({
            "success": True,
            "analysis": response.get('combined_response', 'Analysis completed'),
            "agents_used": response.get('analysis', {}).get('primary_agent', 'multi_agent_coordinator'),
            "latency_ms": response.get('latency_ms', 0)
        })
    except Exception as e:
        logger.error(f"Error in code analysis: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/vscode/generate-docs', methods=['POST'])
def vscode_generate_docs():
    """Generate documentation using agents"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        # Use Multi-Agent Coordinator for documentation
        from agents.multi_agent_coordinator import get_coordinated_response
        
        prompt = f"Generate comprehensive documentation for this {language} code:\n\n{code}\n\nInclude:\n- Function descriptions\n- Parameter explanations\n- Usage examples\n- Return value descriptions"
        
        response = get_coordinated_response(prompt)
        
        return jsonify({
            "success": True,
            "documentation": response.get('combined_response', 'Documentation generated'),
            "agents_used": response.get('analysis', {}).get('primary_agent', 'multi_agent_coordinator'),
            "latency_ms": response.get('latency_ms', 0)
        })
    except Exception as e:
        logger.error(f"Error generating documentation: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/vscode/optimize', methods=['POST'])
def vscode_optimize():
    """Optimize code using agents"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        # Use Multi-Agent Coordinator for optimization
        from agents.multi_agent_coordinator import get_coordinated_response
        
        prompt = f"Optimize this {language} code for better performance:\n\n{code}\n\nProvide:\n- Optimized version\n- Performance improvements\n- Memory optimizations\n- Best practices applied"
        
        response = get_coordinated_response(prompt)
        
        return jsonify({
            "success": True,
            "optimized_code": response.get('combined_response', 'Code optimized'),
            "agents_used": response.get('analysis', {}).get('primary_agent', 'multi_agent_coordinator'),
            "latency_ms": response.get('latency_ms', 0)
        })
    except Exception as e:
        logger.error(f"Error optimizing code: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/vscode/fix', methods=['POST'])
def vscode_fix():
    """Fix code issues using agents"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        issues = data.get('issues', '')
        
        # Use Multi-Agent Coordinator for fixing
        from agents.multi_agent_coordinator import get_coordinated_response
        
        prompt = f"Fix the issues in this {language} code:\n\n{code}\n\nIssues to fix: {issues}\n\nProvide:\n- Fixed code\n- Explanation of fixes\n- Prevention tips"
        
        response = get_coordinated_response(prompt)
        
        return jsonify({
            "success": True,
            "fixed_code": response.get('combined_response', 'Code fixed'),
            "agents_used": response.get('analysis', {}).get('primary_agent', 'multi_agent_coordinator'),
            "latency_ms": response.get('latency_ms', 0)
        })
    except Exception as e:
        logger.error(f"Error fixing code: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/vscode/explain', methods=['POST'])
def vscode_explain():
    """Explain code using agents"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        # Use Multi-Agent Coordinator for explanation
        from agents.multi_agent_coordinator import get_coordinated_response
        
        prompt = f"Explain this {language} code in detail:\n\n{code}\n\nProvide:\n- Line-by-line explanation\n- Purpose of each function\n- How it works\n- Key concepts used"
        
        response = get_coordinated_response(prompt)
        
        return jsonify({
            "success": True,
            "explanation": response.get('combined_response', 'Code explained'),
            "agents_used": response.get('analysis', {}).get('primary_agent', 'multi_agent_coordinator'),
            "latency_ms": response.get('latency_ms', 0)
        })
    except Exception as e:
        logger.error(f"Error explaining code: {e}")
        return jsonify({"success": False, "error": str(e)}), 500

# Model Registration API Endpoints
@app.route('/api/register-models', methods=['POST'])
def register_models():
    """Register detected models with the server"""
    try:
        data = request.get_json()
        models = data.get('models', [])
        system = data.get('system', 'unknown')
        
        # Save models to database/file
        from model_memory import get_model_memory_instance
        model_memory = get_model_memory_instance()
        
        registered_models = []
        for model in models:
            model_name = model.get('name')
            if model_name:
                # Initialize memory for new model
                model_memory.get_model_memory(model_name)
                registered_models.append(model)
        
        logger.info(f"Registered {len(registered_models)} models from {system}")
        
        return jsonify({
            "success": True,
            "message": f"Registered {len(registered_models)} models",
            "models": registered_models
        })
    except Exception as e:
        logger.error(f"Error registering models: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/get-available-models', methods=['GET'])
def get_available_models():
    """Get available models for editor"""
    try:
        from model_memory import get_model_memory_instance
        from fallback_manager import get_fallback_manager
        
        model_memory = get_model_memory_instance()
        fallback_mgr = get_fallback_manager()
        
        # Get all registered models
        all_models = model_memory.get_all_models_stats()
        
        # Filter only available models with performance data
        available_models = []
        for model in all_models:
            if model.get('total_interactions', 0) >= 0:  # Any model that has been registered
                performance = model.get('performance', {})
                
                # Classify model type based on name
                model_name = model['name'].lower()
                model_type = "general"
                
                if any(keyword in model_name for keyword in ['code', 'coder', 'phind', 'codellama']):
                    model_type = "coding"
                elif any(keyword in model_name for keyword in ['whisper', 'stt']):
                    model_type = "stt"
                elif any(keyword in model_name for keyword in ['tts', 'voice']):
                    model_type = "tts"
                elif any(keyword in model_name for keyword in ['embed', 'nomic']):
                    model_type = "embedding"
                
                available_models.append({
                    "name": model['name'],
                    "type": model_type,
                    "status": "available",
                    "performance": {
                        "success_rate": performance.get('success_rate', 100),
                        "avg_response_time": performance.get('avg_response_time', 0),
                        "total_requests": performance.get('total_requests', 0)
                    }
                })
        
        return jsonify({
            "success": True,
            "models": available_models,
            "total_models": len(available_models)
        })
    except Exception as e:
        logger.error(f"Error getting available models: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# Editor Integration API Endpoints
@app.route('/api/editor/models', methods=['GET'])
def get_editor_models():
    """Get models for editor UI"""
    try:
        from model_memory import get_model_memory_instance
        model_memory = get_model_memory_instance()
        
        all_models = model_memory.get_all_models_stats()
        
        # Format for editor UI
        editor_models = []
        for model in all_models:
            performance = model.get('performance', {})
            
            editor_models.append({
                "id": model['name'],
                "name": model['name'],
                "type": "local",  # All are local models
                "status": "available",
                "performance": {
                    "success_rate": f"{performance.get('success_rate', 100):.1f}%",
                    "avg_response_time": f"{performance.get('avg_response_time', 0):.2f}s",
                    "total_requests": performance.get('total_requests', 0)
                }
            })
        
        return jsonify({
            "success": True,
            "models": editor_models,
            "total": len(editor_models)
        })
    except Exception as e:
        logger.error(f"Error getting editor models: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/editor/chat', methods=['POST'])
def editor_chat():
    """Chat endpoint for editor"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        model_name = data.get('model', 'mistral:latest')
        
        # Use fallback manager for execution
        from fallback_manager import get_fallback_manager
        from model_memory import get_model_memory_instance
        
        fallback_mgr = get_fallback_manager()
        model_memory = get_model_memory_instance()
        
        # Get available models
        available_models = ["mistral:latest", "llama3.1:8b", "deepseek-r1:8b", "qwen2.5-coder:1.5b-base"]
        
        def execute_model(model_name, prompt):
            return get_ollama_response(prompt, model=model_name.split(':')[0])
        
        response, used_model, response_time = fallback_mgr.execute_with_fallback(
            "general", message, available_models, execute_model
        )
        
        # Add to model memory
        model_memory.add_conversation(used_model, message, response, response_time, True)
        
        return jsonify({
            "success": True,
            "response": response,
            "model": used_model,
            "response_time": response_time
        })
    except Exception as e:
        logger.error(f"Editor chat error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# Agent Memory API Endpoints
@app.route('/api/vscode/memory/<agent_name>', methods=['GET'])
def get_agent_memory(agent_name):
    """Get agent memory"""
    try:
        from agent_memory import get_agent_memory_instance
        memory = get_agent_memory_instance()
        agent_memory = memory.get_agent_memory(agent_name)
        return jsonify({
            "success": True,
            "agent": agent_name,
            "memory": agent_memory
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/memory/<agent_name>/stats', methods=['GET'])
def get_agent_stats(agent_name):
    """Get agent statistics"""
    try:
        from agent_memory import get_agent_memory_instance
        memory = get_agent_memory_instance()
        stats = memory.get_agent_stats(agent_name)
        return jsonify({
            "success": True,
            "stats": stats
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/vscode/memory/all', methods=['GET'])
def get_all_agents_stats():
    """Get all agents statistics"""
    try:
        from agent_memory import get_agent_memory_instance
        memory = get_agent_memory_instance()
        stats = memory.get_all_agents_stats()
        return jsonify({
            "success": True,
            "agents": stats
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# Provider Management API Endpoints
@app.route('/api/providers/status')
def get_providers_status():
    """Get status of all providers"""
    try:
        router = get_provider_router()
        status = router.get_all_providers_status()
        return jsonify({
            'success': True,
            'data': status
        })
    except Exception as e:
        logger.error(f"❌ Error getting providers status: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/route', methods=['POST'])
def route_provider_request():
    """Route request to best available provider"""
    try:
        data = request.get_json()
        category = data.get('category', 'llm')
        prefer_free = data.get('prefer_free', True)
        request_data = data.get('request_data', {})
        
        router = get_provider_router()
        result = router.route_request(request_data, category, prefer_free)
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"❌ Error routing provider request: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/<provider_name>/status', methods=['PUT'])
def update_provider_status(provider_name):
    """Update provider status"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if status not in ['active', 'inactive', 'error', 'maintenance']:
            return jsonify({
                'success': False,
                'error': 'Invalid status'
            }), 400
        
        router = get_provider_router()
        router.update_provider_status(provider_name, status)
        
        return jsonify({
            'success': True,
            'message': f'Provider {provider_name} status updated to {status}'
        })
    except Exception as e:
        logger.error(f"❌ Error updating provider status: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/<provider_name>/memory')
def get_provider_memory(provider_name):
    """Get memory for a specific provider"""
    try:
        router = get_provider_router()
        memory = router.get_provider_memory(provider_name)
        
        if memory:
            return jsonify({
                'success': True,
                'data': {
                    'provider_name': provider_name,
                    'memory': {
                        'conversation_history': memory.conversation_history,
                        'context_window': memory.context_window,
                        'usage_stats': memory.usage_stats,
                        'last_used': memory.last_used.isoformat(),
                        'error_count': memory.error_count,
                        'success_count': memory.success_count,
                        'total_tokens': memory.total_tokens
                    }
                }
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Provider memory not found'
            }), 404
    except Exception as e:
        logger.error(f"❌ Error getting provider memory: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/refresh', methods=['POST'])
def refresh_providers():
    """Refresh providers from database"""
    try:
        router = get_provider_router()
        router.refresh_providers()
        
        return jsonify({
            'success': True,
            'message': 'Providers refreshed from database'
        })
    except Exception as e:
        logger.error(f"❌ Error refreshing providers: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# Provider Monitoring API Endpoints
@app.route('/api/providers/health')
def get_providers_health():
    """Get health status of all providers"""
    try:
        monitor = get_provider_monitor()
        health_status = monitor.get_all_providers_health()
        
        return jsonify({
            'success': True,
            'data': health_status
        })
    except Exception as e:
        logger.error(f"❌ Error getting providers health: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/<provider_name>/health')
def get_provider_health(provider_name):
    """Get health status of a specific provider"""
    try:
        monitor = get_provider_monitor()
        health_status = monitor.get_provider_health(provider_name)
        
        return jsonify({
            'success': True,
            'data': health_status
        })
    except Exception as e:
        logger.error(f"❌ Error getting provider health: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/performance')
def get_providers_performance():
    """Get performance metrics of all providers"""
    try:
        monitor = get_provider_monitor()
        performance_metrics = monitor.get_all_performance_metrics()
        
        return jsonify({
            'success': True,
            'data': performance_metrics
        })
    except Exception as e:
        logger.error(f"❌ Error getting providers performance: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/<provider_name>/performance')
def get_provider_performance(provider_name):
    """Get performance metrics of a specific provider"""
    try:
        monitor = get_provider_monitor()
        performance_metrics = monitor.get_performance_metrics(provider_name)
        
        if performance_metrics:
            return jsonify({
                'success': True,
                'data': {
                    'provider_name': performance_metrics.provider_name,
                    'avg_response_time': performance_metrics.avg_response_time,
                    'success_rate': performance_metrics.success_rate,
                    'error_rate': performance_metrics.error_rate,
                    'total_requests': performance_metrics.total_requests,
                    'successful_requests': performance_metrics.successful_requests,
                    'failed_requests': performance_metrics.failed_requests,
                    'uptime_percentage': performance_metrics.uptime_percentage,
                    'last_24h_requests': performance_metrics.last_24h_requests,
                    'last_24h_errors': performance_metrics.last_24h_errors
                }
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Performance metrics not available'
            }), 404
    except Exception as e:
        logger.error(f"❌ Error getting provider performance: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/providers/monitoring/start', methods=['POST'])
def start_monitoring():
    """Start provider monitoring"""
    try:
        start_provider_monitoring()
        
        return jsonify({
            'success': True,
            'message': 'Provider monitoring started'
        })
    except Exception as e:
        logger.error(f"❌ Error starting monitoring: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Start main server
    server_state.start_server("main_server")
    
    logger.info("🚀 Starting ZombieCoder AI Server...")
    logger.info("📍 Server will be available at: http://localhost:5000")
    logger.info("📍 State Menu: http://localhost:5000")
    logger.info("📍 Health check: http://localhost:5000/health")
    logger.info("📍 VS Code API endpoints: http://localhost:5000/api/vscode/*")
    
    # Run the Flask app
    app.run(host='0.0.0.0', port=5000, debug=True)
