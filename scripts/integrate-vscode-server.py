#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZombieCoder VS Code Server Integration
Integrates VS Code extension with ZombieCoder server
"""

import os
import sys
import json
import time
import requests
import subprocess
import threading
from pathlib import Path

class VSCodeIntegration:
    def __init__(self):
        self.server_url = "http://localhost:5000"
        self.vscode_extension_path = Path("scripts/vscode-extension")
        self.server_path = Path("server")
        self.project_root = Path.cwd()
        
    def check_prerequisites(self):
        """Check if all prerequisites are met"""
        print("🔍 Checking prerequisites...")
        
        # Check if we're in the right directory
        if not self.server_path.exists():
            print("❌ Server directory not found. Please run from ZombieCoder root.")
            return False
            
        if not self.vscode_extension_path.exists():
            print("❌ VS Code extension directory not found.")
            return False
            
        # Check Python
        try:
            subprocess.run(["python", "--version"], check=True, capture_output=True)
            print("✅ Python found")
        except:
            print("❌ Python not found. Please install Python 3.8+")
            return False
            
        # Check Node.js
        try:
            subprocess.run(["node", "--version"], check=True, capture_output=True)
            print("✅ Node.js found")
        except:
            print("❌ Node.js not found. Please install Node.js 16+")
            return False
            
        # Check npm
        try:
            subprocess.run(["npm", "--version"], check=True, capture_output=True)
            print("✅ npm found")
        except:
            print("❌ npm not found. Please install npm")
            return False
            
        # Check VS Code
        try:
            subprocess.run(["code", "--version"], check=True, capture_output=True)
            print("✅ VS Code found")
        except:
            print("❌ VS Code not found. Please install VS Code")
            return False
            
        return True
        
    def build_extension(self):
        """Build the VS Code extension"""
        print("🔧 Building VS Code extension...")
        
        try:
            # Change to extension directory
            os.chdir(self.vscode_extension_path)
            
            # Install dependencies
            print("📦 Installing dependencies...")
            subprocess.run(["npm", "install"], check=True)
            
            # Compile extension
            print("🔨 Compiling extension...")
            subprocess.run(["npm", "run", "compile"], check=True)
            
            print("✅ Extension built successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to build extension: {e}")
            return False
        finally:
            # Return to project root
            os.chdir(self.project_root)
            
    def install_extension(self):
        """Install the VS Code extension"""
        print("🔌 Installing VS Code extension...")
        
        try:
            os.chdir(self.vscode_extension_path)
            subprocess.run(["code", "--install-extension", "."], check=True)
            print("✅ Extension installed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install extension: {e}")
            return False
        finally:
            os.chdir(self.project_root)
            
    def start_server(self):
        """Start the ZombieCoder server"""
        print("🚀 Starting ZombieCoder server...")
        
        try:
            os.chdir(self.server_path)
            
            # Check if virtual environment exists
            if not Path("venv").exists():
                print("📦 Creating virtual environment...")
                subprocess.run(["python", "-m", "venv", "venv"], check=True)
                
            # Activate virtual environment and start server
            if os.name == 'nt':  # Windows
                activate_script = "venv\\Scripts\\activate.bat"
                subprocess.run([activate_script, "&&", "python", "app.py"], shell=True)
            else:  # Unix/Linux/Mac
                activate_script = "venv/bin/activate"
                subprocess.run(["source", activate_script, "&&", "python", "app.py"], shell=True)
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to start server: {e}")
            return False
        finally:
            os.chdir(self.project_root)
            
    def check_server_status(self):
        """Check if server is running"""
        try:
            response = requests.get(f"{self.server_url}/api/vscode/status", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'ready':
                    print(f"✅ Server is running ({data.get('providers_count', 0)} providers available)")
                    return True
            return False
        except:
            return False
            
    def wait_for_server(self, timeout=60):
        """Wait for server to start"""
        print("⏳ Waiting for server to start...")
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.check_server_status():
                return True
            time.sleep(2)
            
        return False
        
    def test_integration(self):
        """Test the VS Code integration"""
        print("🧪 Testing VS Code integration...")
        
        try:
            # Test server status
            response = requests.get(f"{self.server_url}/api/vscode/status")
            if response.status_code == 200:
                print("✅ Server status endpoint working")
            else:
                print("❌ Server status endpoint failed")
                return False
                
            # Test agents endpoint
            response = requests.get(f"{self.server_url}/api/vscode/agents")
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('agents'):
                    print(f"✅ Agents endpoint working ({len(data['agents'])} agents available)")
                else:
                    print("❌ Agents endpoint failed")
                    return False
            else:
                print("❌ Agents endpoint failed")
                return False
                
            # Test chat endpoint
            test_data = {
                "message": "Hello, this is a test message",
                "agent": "assistant",
                "context": {
                    "file_path": "test.py",
                    "language": "python"
                }
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/chat", json=test_data)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Chat endpoint working")
                else:
                    print("❌ Chat endpoint failed")
                    return False
            else:
                print("❌ Chat endpoint failed")
                return False
                
            print("🎉 All integration tests passed!")
            return True
            
        except Exception as e:
            print(f"❌ Integration test failed: {e}")
            return False
            
    def create_quick_start_script(self):
        """Create a quick start script"""
        script_content = '''@echo off
echo ========================================
echo 🚀 ZombieCoder VS Code Quick Start
echo ========================================
echo.

echo 📍 Starting ZombieCoder server...
start "ZombieCoder Server" cmd /k "cd /d "%~dp0server" && venv\\Scripts\\activate.bat && python app.py"

echo ⏳ Waiting for server to start...
timeout /t 10 /nobreak >nul

echo 🔌 Installing VS Code extension...
cd /d "%~dp0scripts\\vscode-extension"
npm install
npm run compile
code --install-extension .

echo.
echo ✅ Setup complete!
echo.
echo 📋 Next steps:
echo 1. Restart VS Code
echo 2. Open any file or folder
echo 3. Use Ctrl+Shift+P to open command palette
echo 4. Type "ZombieCoder" to see available commands
echo.
echo 💡 Available shortcuts:
echo - Ctrl+Shift+Z: Chat with agent
echo - Ctrl+Shift+R: Code review
echo - Ctrl+Shift+A: Analyze file
echo - Ctrl+Shift+D: Generate docs
echo - Ctrl+Shift+O: Optimize code
echo.

pause
'''
        
        script_path = self.project_root / "quick-start-vscode.bat"
        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(script_content)
            
        print(f"✅ Quick start script created: {script_path}")
        
    def run_full_setup(self):
        """Run the complete setup process"""
        print("🚀 Starting ZombieCoder VS Code Integration Setup")
        print("=" * 50)
        
        # Check prerequisites
        if not self.check_prerequisites():
            print("❌ Prerequisites not met. Please install required software.")
            return False
            
        # Build extension
        if not self.build_extension():
            print("❌ Failed to build extension.")
            return False
            
        # Install extension
        if not self.install_extension():
            print("❌ Failed to install extension.")
            return False
            
        # Create quick start script
        self.create_quick_start_script()
        
        print("\n🎉 Setup completed successfully!")
        print("\n📋 Next steps:")
        print("1. Start the ZombieCoder server: scripts/start-zombiecoder-server.bat")
        print("2. Restart VS Code")
        print("3. Open any file or folder")
        print("4. Use Ctrl+Shift+P and type 'ZombieCoder' to see commands")
        print("\n💡 Quick start: Run 'quick-start-vscode.bat' for automatic setup")
        
        return True

def main():
    integration = VSCodeIntegration()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "setup":
            integration.run_full_setup()
        elif command == "build":
            integration.build_extension()
        elif command == "install":
            integration.install_extension()
        elif command == "test":
            integration.test_integration()
        elif command == "status":
            if integration.check_server_status():
                print("✅ Server is running")
            else:
                print("❌ Server is not running")
        else:
            print("Usage: python integrate-vscode-server.py [setup|build|install|test|status]")
    else:
        integration.run_full_setup()

if __name__ == "__main__":
    main() 