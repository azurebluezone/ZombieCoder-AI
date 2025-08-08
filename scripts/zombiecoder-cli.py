#!/usr/bin/env python3
"""
ZombieCoder Global CLI Tool
===========================
This tool allows you to interact with ZombieCoder servers from any folder.
Usage: python zombiecoder-cli.py [command] [options]
"""

import sys
import os
import requests
import json
import subprocess
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

class ZombieCoderCLI:
    def __init__(self):
        self.api_url = "http://localhost:5000"
        self.admin_url = "http://localhost:3000"
        self.voice_url = "http://localhost:5001"
        
    def check_servers(self):
        """Check if all servers are running"""
        servers = {
            "Backend API": self.api_url,
            "Admin Panel": self.admin_url,
            "Voice Server": self.voice_url
        }
        
        print("🔍 Checking server status...")
        for name, url in servers.items():
            try:
                response = requests.get(url, timeout=3)
                if response.status_code == 200:
                    print(f"✅ {name}: Running")
                else:
                    print(f"⚠️  {name}: Responding but status {response.status_code}")
            except requests.exceptions.RequestException:
                print(f"❌ {name}: Not running")
                
    def start_services(self):
        """Start all services in background"""
        print("🚀 Starting ZombieCoder services...")
        
        # Get the script directory
        script_dir = Path(__file__).parent
        start_script = script_dir / "start-background-services.bat"
        
        if start_script.exists():
            subprocess.Popen([str(start_script)], shell=True)
            print("✅ Services started in background!")
            print("📋 You can now work from any folder!")
        else:
            print("❌ Start script not found!")
            
    def chat_with_agent(self, agent_name, message):
        """Chat with a specific agent"""
        try:
            # Try the correct API endpoint based on the server structure
            response = requests.post(f"{self.api_url}/api/agents/chat", json={
                "agent": agent_name,
                "message": message
            })
            if response.status_code == 200:
                result = response.json()
                print(f"🤖 {agent_name}: {result.get('response', result.get('message', 'No response'))}")
            else:
                # Try alternative endpoint
                response = requests.post(f"{self.api_url}/api/chat", json={
                    "agent": agent_name,
                    "message": message
                })
                if response.status_code == 200:
                    result = response.json()
                    print(f"🤖 {agent_name}: {result.get('response', result.get('message', 'No response'))}")
                else:
                    print(f"❌ Error: {response.status_code}")
        except Exception as e:
            print(f"❌ Connection error: {e}")
            
    def list_agents(self):
        """List available agents"""
        try:
            # Try the correct API endpoint
            response = requests.get(f"{self.api_url}/api/agents")
            if response.status_code == 200:
                agents = response.json()
                print("🤖 Available Agents:")
                for agent in agents:
                    print(f"  - {agent['name']}: {agent.get('description', 'No description')}")
            else:
                print("❌ Could not fetch agents")
        except Exception as e:
            print(f"❌ Connection error: {e}")
            
    def open_admin_panel(self):
        """Open admin panel in browser"""
        import webbrowser
        webbrowser.open(self.admin_url)
        print(f"🌐 Opening admin panel: {self.admin_url}")
        
    def open_vscode(self):
        """Open VS Code with ZombieCoder extension"""
        import subprocess
        import os
        
        try:
            current_dir = os.getcwd()
            subprocess.Popen(["code", current_dir])
            print("💻 Opening VS Code with ZombieCoder extension!")
            print("📋 Use these shortcuts:")
            print("   - Ctrl+Shift+Z: Chat with agent")
            print("   - Ctrl+Shift+R: Code review")
            print("   - Right-click: Explain/Fix code")
        except Exception as e:
            print(f"❌ Error opening VS Code: {e}")
            print("💡 Make sure VS Code is installed and 'code' command is in PATH")
            
    def open_rest_client(self):
        """Open REST Client for API testing"""
        import subprocess
        import os
        
        try:
            rest_client_file = os.path.join(os.getcwd(), "scripts", "rest-client", "zombiecoder-api.http")
            if os.path.exists(rest_client_file):
                subprocess.Popen(["code", rest_client_file])
                print("🔧 Opening REST Client for API testing!")
                print("📋 Install 'REST Client' extension in VS Code for best experience")
            else:
                print("❌ REST Client file not found")
        except Exception as e:
            print(f"❌ Error opening REST Client: {e}")
            
    def start_cursor_proxy(self):
        """Start Cursor proxy server"""
        import subprocess
        import os
        
        try:
            proxy_dir = os.path.join(os.getcwd(), "scripts", "cursor-proxy")
            if os.path.exists(proxy_dir):
                print("🚀 Starting Cursor Proxy Server...")
                print("📡 Proxy will be available at: http://localhost:11434")
                print("📋 Make sure to configure Cursor Editor")
                print("💡 Use 'cursor-config' command to setup Cursor")
                print()
                
                # Change to proxy directory and start server
                os.chdir(proxy_dir)
                subprocess.run(["python", "proxy_server.py"])
            else:
                print("❌ Cursor proxy directory not found")
                print("💡 Make sure you're in the correct project directory")
        except Exception as e:
            print(f"❌ Error starting Cursor proxy: {e}")
            
    def setup_cursor_config(self):
        """Setup Cursor configuration"""
        import os
        import shutil
        
        try:
            # Get user home directory
            home_dir = os.path.expanduser("~")
            cursor_config_dir = os.path.join(home_dir, ".cursor")
            cursor_config_file = os.path.join(cursor_config_dir, "config.json")
            
            # Source config file
            source_config = os.path.join(os.getcwd(), "scripts", "cursor-proxy", "cursor-config.json")
            
            if not os.path.exists(source_config):
                print("❌ Cursor config template not found")
                return
                
            # Create .cursor directory if it doesn't exist
            if not os.path.exists(cursor_config_dir):
                os.makedirs(cursor_config_dir)
                print(f"📁 Created directory: {cursor_config_dir}")
            
            # Copy config file
            shutil.copy2(source_config, cursor_config_file)
            print(f"✅ Cursor configuration setup complete!")
            print(f"📁 Config file: {cursor_config_file}")
            print()
            print("📋 Next steps:")
            print("1. Restart Cursor Editor")
            print("2. Start proxy server: python scripts/zombiecoder-cli.py cursor-proxy")
            print("3. Use Cursor normally - it will use local agents!")
            
        except Exception as e:
            print(f"❌ Error setting up Cursor config: {e}")
            print("💡 Manual setup:")
            print("1. Copy scripts/cursor-proxy/cursor-config.json to ~/.cursor/config.json")
            print("2. Restart Cursor Editor")
        
    def show_help(self):
        """Show help information"""
        help_text = """
ZombieCoder CLI Tool
====================

Commands:
  status              - Check server status
  start               - Start all services in background
  agents              - List available agents
  chat <agent> <msg>  - Chat with specific agent
  admin               - Open admin panel
  vscode              - Open VS Code with extension
  rest-client         - Open REST Client for API testing
  cursor-proxy        - Start Cursor proxy server
  cursor-config       - Setup Cursor configuration
  help                - Show this help

Examples:
  python zombiecoder-cli.py status
  python zombiecoder-cli.py start
  python zombiecoder-cli.py agents
  python zombiecoder-cli.py chat assistant "Hello, how are you?"
  python zombiecoder-cli.py admin
  python zombiecoder-cli.py vscode
  python zombiecoder-cli.py rest-client
  python zombiecoder-cli.py cursor-proxy
  python zombiecoder-cli.py cursor-config
        """
        print(help_text)

def main():
    cli = ZombieCoderCLI()
    
    if len(sys.argv) < 2:
        cli.show_help()
        return
        
    command = sys.argv[1].lower()
    
    if command == "status":
        cli.check_servers()
    elif command == "start":
        cli.start_services()
    elif command == "agents":
        cli.list_agents()
    elif command == "chat":
        if len(sys.argv) < 4:
            print("❌ Usage: chat <agent> <message>")
            return
        agent = sys.argv[2]
        message = " ".join(sys.argv[3:])
        cli.chat_with_agent(agent, message)
    elif command == "admin":
        cli.open_admin_panel()
    elif command == "vscode":
        cli.open_vscode()
    elif command == "rest-client":
        cli.open_rest_client()
    elif command == "cursor-proxy":
        cli.start_cursor_proxy()
    elif command == "cursor-config":
        cli.setup_cursor_config()
    elif command == "help":
        cli.show_help()
    else:
        print(f"❌ Unknown command: {command}")
        cli.show_help()

if __name__ == "__main__":
    main() 