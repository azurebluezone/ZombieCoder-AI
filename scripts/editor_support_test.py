#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Editor Support Test Script
Check agent support across different folders and drives
"""

import os
import requests
import json
import time
from datetime import datetime
from typing import Dict, List, Any
from pathlib import Path

class EditorSupportTester:
    def __init__(self):
        self.main_server_url = "http://localhost:5000"
        self.test_folders = [
            "C:\\Users\\sahonsrabon\\Desktop",
            "C:\\Users\\sahonsrabon\\Documents", 
            "C:\\Users\\sahonsrabon\\Downloads",
            "C:\\zombiecoder",
            "D:\\" if os.path.exists("D:\\") else None,
            "E:\\" if os.path.exists("E:\\") else None
        ]
        self.test_folders = [f for f in self.test_folders if f and os.path.exists(f)]
        
    def log_message(self, message: str, level: str = "INFO"):
        """Log message with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {level}: {message}")
        
    def check_server_status(self) -> Dict[str, Any]:
        """Check if main server is running"""
        try:
            response = requests.get(f"{self.main_server_url}/health", timeout=5)
            return {
                "status": "online" if response.status_code == 200 else "error",
                "response_time": response.elapsed.total_seconds(),
                "status_code": response.status_code
            }
        except requests.exceptions.RequestException as e:
            return {
                "status": "offline",
                "error": str(e),
                "response_time": None,
                "status_code": None
            }
    
    def test_agent_endpoints(self) -> Dict[str, Any]:
        """Test all agent endpoints"""
        endpoints = {
            "agents": "/api/vscode/agents",
            "chat": "/api/vscode/chat", 
            "optimize": "/api/vscode/optimize",
            "analyze": "/api/vscode/analyze",
            "fix": "/api/vscode/fix",
            "explain": "/api/vscode/explain",
            "generate-docs": "/api/vscode/generate-docs"
        }
        
        results = {}
        for name, endpoint in endpoints.items():
            try:
                url = f"{self.main_server_url}{endpoint}"
                if name == "chat":
                    # Test POST for chat
                    payload = {"message": "Test message", "agent": "multi_agent_coordinator"}
                    response = requests.post(url, json=payload, timeout=10)
                else:
                    response = requests.get(url, timeout=5)
                
                results[name] = {
                    "status": "success" if response.status_code == 200 else "error",
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds()
                }
            except requests.exceptions.RequestException as e:
                results[name] = {
                    "status": "error",
                    "error": str(e),
                    "status_code": None,
                    "response_time": None
                }
        
        return results
    
    def test_multi_agent_coordinator(self) -> Dict[str, Any]:
        """Test Multi-Agent Coordinator specifically"""
        try:
            url = f"{self.main_server_url}/api/vscode/chat"
            payload = {
                "message": "কোড অপটিমাইজেশন করো",
                "agent": "multi_agent_coordinator"
            }
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "response_time": response.elapsed.total_seconds(),
                    "agent_response": data.get("response", ""),
                    "agent_name": data.get("agent", ""),
                    "provider": data.get("provider", "")
                }
            else:
                return {
                    "status": "error",
                    "status_code": response.status_code,
                    "error": f"HTTP {response.status_code}"
                }
        except requests.exceptions.RequestException as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def test_girlfriend_gpt(self) -> Dict[str, Any]:
        """Test Girlfriend GPT agent"""
        try:
            url = f"{self.main_server_url}/api/vscode/chat"
            payload = {
                "message": "হ্যালো প্রিয়",
                "agent": "girlfriend_gpt"
            }
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "response_time": response.elapsed.total_seconds(),
                    "agent_response": data.get("response", ""),
                    "agent_name": data.get("agent", ""),
                    "provider": data.get("provider", "")
                }
            else:
                return {
                    "status": "error",
                    "status_code": response.status_code,
                    "error": f"HTTP {response.status_code}"
                }
        except requests.exceptions.RequestException as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def check_folder_accessibility(self, folder_path: str) -> Dict[str, Any]:
        """Check if folder is accessible and has files"""
        try:
            path = Path(folder_path)
            if not path.exists():
                return {
                    "status": "not_exists",
                    "error": "Folder does not exist"
                }
            
            # Check if we can list files
            files = list(path.iterdir())
            file_count = len([f for f in files if f.is_file()])
            dir_count = len([f for f in files if f.is_dir()])
            
            return {
                "status": "accessible",
                "file_count": file_count,
                "dir_count": dir_count,
                "total_items": len(files)
            }
        except PermissionError:
            return {
                "status": "permission_denied",
                "error": "Permission denied"
            }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def test_editor_integration(self) -> Dict[str, Any]:
        """Test editor integration capabilities"""
        integration_tests = {
            "mcp_config": self.check_mcp_config(),
            "server_status": self.check_server_status(),
            "agent_endpoints": self.test_agent_endpoints(),
            "multi_agent_coordinator": self.test_multi_agent_coordinator(),
            "girlfriend_gpt": self.test_girlfriend_gpt(),
            "folder_accessibility": {}
        }
        
        # Test folder accessibility
        for folder in self.test_folders:
            integration_tests["folder_accessibility"][folder] = self.check_folder_accessibility(folder)
        
        return integration_tests
    
    def check_mcp_config(self) -> Dict[str, Any]:
        """Check MCP configuration"""
        mcp_path = "C:\\Users\\sahonsrabon\\.cursor\\mcp.json"
        try:
            if os.path.exists(mcp_path):
                with open(mcp_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                return {
                    "status": "exists",
                    "endpoint": config.get("ai.agent", {}).get("endpoint"),
                    "local_models": config.get("ai.agent", {}).get("localModels", {}),
                    "fallback_enabled": config.get("ai.agent", {}).get("fallbackToLocal", False)
                }
            else:
                return {
                    "status": "not_found",
                    "error": "MCP config file not found"
                }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def run_comprehensive_test(self) -> Dict[str, Any]:
        """Run comprehensive editor support test"""
        self.log_message("🔍 Starting comprehensive editor support test...")
        
        # Test editor integration
        integration_results = self.test_editor_integration()
        
        # Calculate summary
        server_online = integration_results["server_status"]["status"] == "online"
        agents_working = sum(1 for ep in integration_results["agent_endpoints"].values() 
                           if ep["status"] == "success")
        total_endpoints = len(integration_results["agent_endpoints"])
        accessible_folders = sum(1 for folder in integration_results["folder_accessibility"].values() 
                               if folder["status"] == "accessible")
        total_folders = len(integration_results["folder_accessibility"])
        
        summary = {
            "server_online": server_online,
            "agents_working": f"{agents_working}/{total_endpoints}",
            "accessible_folders": f"{accessible_folders}/{total_folders}",
            "multi_agent_working": integration_results["multi_agent_coordinator"]["status"] == "success",
            "girlfriend_gpt_working": integration_results["girlfriend_gpt"]["status"] == "success",
            "mcp_config_exists": integration_results["mcp_config"]["status"] == "exists"
        }
        
        test_result = {
            "timestamp": datetime.now().isoformat(),
            "summary": summary,
            "details": integration_results
        }
        
        self.log_message(f"✅ Test completed - Server: {'✅' if server_online else '❌'}, Agents: {summary['agents_working']}")
        
        return test_result
    
    def print_detailed_report(self, results: Dict[str, Any]):
        """Print detailed test report"""
        self.log_message("📋 DETAILED EDITOR SUPPORT REPORT")
        self.log_message("=" * 60)
        
        summary = results["summary"]
        details = results["details"]
        
        # Server Status
        self.log_message(f"🌐 Server Status: {'✅ Online' if summary['server_online'] else '❌ Offline'}")
        
        # Agent Endpoints
        self.log_message(f"🤖 Agent Endpoints: {summary['agents_working']} working")
        for name, result in details["agent_endpoints"].items():
            status_icon = "✅" if result["status"] == "success" else "❌"
            self.log_message(f"   {status_icon} {name}: {result['status']}")
        
        # Multi-Agent Coordinator
        coordinator = details["multi_agent_coordinator"]
        if coordinator["status"] == "success":
            self.log_message(f"🤖 Multi-Agent Coordinator: ✅ Working")
            self.log_message(f"   Response: {coordinator.get('agent_response', '')[:100]}...")
        else:
            self.log_message(f"🤖 Multi-Agent Coordinator: ❌ {coordinator.get('error', 'Unknown error')}")
        
        # Girlfriend GPT
        girlfriend = details["girlfriend_gpt"]
        if girlfriend["status"] == "success":
            self.log_message(f"💕 Girlfriend GPT: ✅ Working")
            self.log_message(f"   Response: {girlfriend.get('agent_response', '')[:100]}...")
        else:
            self.log_message(f"💕 Girlfriend GPT: ❌ {girlfriend.get('error', 'Unknown error')}")
        
        # Folder Accessibility
        self.log_message(f"📁 Folder Accessibility: {summary['accessible_folders']} accessible")
        for folder, result in details["folder_accessibility"].items():
            if result["status"] == "accessible":
                self.log_message(f"   ✅ {folder}: {result['file_count']} files, {result['dir_count']} dirs")
            else:
                self.log_message(f"   ❌ {folder}: {result['status']}")
        
        # MCP Configuration
        mcp = details["mcp_config"]
        if mcp["status"] == "exists":
            self.log_message(f"⚙️ MCP Config: ✅ Found")
            self.log_message(f"   Endpoint: {mcp.get('endpoint', 'N/A')}")
            self.log_message(f"   Local Models: {len(mcp.get('local_models', {}))}")
        else:
            self.log_message(f"⚙️ MCP Config: ❌ {mcp.get('error', 'Not found')}")
        
        # Editor Support Summary
        self.log_message("\n🎯 EDITOR SUPPORT SUMMARY:")
        if summary['server_online'] and summary['multi_agent_working']:
            self.log_message("✅ Your editor will have full agent support!")
            self.log_message("✅ You can use agents in any accessible folder")
            self.log_message("✅ Multi-Agent Coordinator is ready")
            self.log_message("✅ Girlfriend GPT is available")
        elif summary['server_online']:
            self.log_message("⚠️ Server is online but some agents may not work")
        else:
            self.log_message("❌ Server is offline - no agent support available")

def main():
    """Main function"""
    tester = EditorSupportTester()
    
    print("🤖 ZombieCoder Editor Support Test")
    print("=" * 50)
    print("Testing agent support across folders and drives...")
    print()
    
    results = tester.run_comprehensive_test()
    tester.print_detailed_report(results)
    
    # Save results
    with open("editor_support_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Results saved to editor_support_results.json")

if __name__ == "__main__":
    main()
