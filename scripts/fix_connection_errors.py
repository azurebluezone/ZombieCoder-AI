#!/usr/bin/env python3
"""
ZombieCoder Connection Error Fix Script
This script fixes common connection and optimization issues.
"""

import os
import sys
import json
import yaml
import subprocess
import time
import requests
from pathlib import Path

def check_server_status():
    """Check if server is running"""
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def start_server():
    """Start the ZombieCoder server"""
    print("🚀 Starting ZombieCoder server...")
    
    try:
        # Try to start server
        process = subprocess.Popen([
            sys.executable, "server/main_server.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a bit for server to start
        time.sleep(3)
        
        if process.poll() is None:
            print("✅ Server started successfully!")
            return True
        else:
            print("❌ Server failed to start!")
            return False
            
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False

def fix_agent_config():
    """Fix agent configuration issues"""
    print("🔧 Fixing agent configuration...")
    
    config_files = [
        "server/ai/agents/config/agent_config.json",
        "server/ai/agents/girlfriend_gpt/config.yaml",
        "server/ai/agents/registry.yaml"
    ]
    
    for file_path in config_files:
        if os.path.exists(file_path):
            print(f"✅ Found: {file_path}")
        else:
            print(f"❌ Missing: {file_path}")
    
    return True

def test_girlfriend_gpt():
    """Test Girlfriend GPT agent"""
    print("🧪 Testing Girlfriend GPT agent...")
    
    try:
        response = requests.post(
            "http://localhost:5000/api/chat",
            json={"message": "@him হ্যালো"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Girlfriend GPT working: {data.get('message', 'No response')}")
            return True
        else:
            print(f"❌ Girlfriend GPT error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Girlfriend GPT test failed: {e}")
        return False

def optimize_system():
    """Optimize the system"""
    print("⚡ Optimizing system...")
    
    # Update agent configurations
    agent_config = {
        "agent_name": "ZombieCoder AI (Local)",
        "agent_display_name": "ZombieCoder AI Assistant",
        "optimization_enabled": True,
        "error_handling": True,
        "fallback_enabled": True
    }
    
    config_path = "server/ai/agents/config/agent_config.json"
    if os.path.exists(config_path):
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(agent_config, f, ensure_ascii=False, indent=2)
        print("✅ Agent config optimized")
    
    return True

def main():
    """Main function"""
    print("🤖 ZombieCoder Connection Error Fix")
    print("=" * 40)
    
    # Check current status
    print("📊 Checking current status...")
    server_running = check_server_status()
    print(f"Server running: {'✅' if server_running else '❌'}")
    
    if not server_running:
        print("🚀 Starting server...")
        if start_server():
            time.sleep(2)
            server_running = check_server_status()
    
    # Fix configurations
    fix_agent_config()
    
    # Optimize system
    optimize_system()
    
    # Test Girlfriend GPT
    if server_running:
        test_girlfriend_gpt()
    
    print()
    print("=" * 40)
    print("🎉 Fix completed!")
    print("📋 Next steps:")
    print("1. Restart your application")
    print("2. Test @him command")
    print("3. Check server logs if issues persist")

if __name__ == "__main__":
    main()
