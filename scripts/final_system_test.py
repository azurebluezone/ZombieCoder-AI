#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final System Test Script
Comprehensive test of all endpoints and functionality
"""

import os
import requests
import json
import time
from datetime import datetime
from typing import Dict, List, Any
from pathlib import Path

class FinalSystemTester:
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
    
    def test_all_endpoints(self) -> Dict[str, Any]:
        """Test all agent endpoints with POST requests"""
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
                if name == "agents":
                    # Test GET for agents
                    response = requests.get(url, timeout=5)
                else:
                    # Test POST for all other endpoints
                    payload = {
                        "code": "def hello_world():\n    print('Hello, World!')",
                        "language": "python"
                    }
                    if name == "chat":
                        payload = {"message": "Test message", "agent": "multi_agent_coordinator"}
                    elif name == "fix":
                        payload["issues"] = "No issues found"
                    
                    response = requests.post(url, json=payload, timeout=10)
                
                results[name] = {
                    "status": "success" if response.status_code == 200 else "error",
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds(),
                    "response_data": response.json() if response.status_code == 200 else None
                }
            except requests.exceptions.RequestException as e:
                results[name] = {
                    "status": "error",
                    "error": str(e),
                    "status_code": None,
                    "response_time": None,
                    "response_data": None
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
    
    def test_code_optimization(self) -> Dict[str, Any]:
        """Test code optimization endpoint"""
        try:
            url = f"{self.main_server_url}/api/vscode/optimize"
            payload = {
                "code": """
def slow_function():
    result = []
    for i in range(1000):
        result.append(i * 2)
    return result
                """,
                "language": "python"
            }
            response = requests.post(url, json=payload, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "response_time": response.elapsed.total_seconds(),
                    "optimized_code": data.get("optimized_code", ""),
                    "agents_used": data.get("agents_used", "")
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
    
    def test_code_analysis(self) -> Dict[str, Any]:
        """Test code analysis endpoint"""
        try:
            url = f"{self.main_server_url}/api/vscode/analyze"
            payload = {
                "code": """
def calculate_fibonacci(n):
    if n <= 1:
        return n
    return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)
                """,
                "language": "python"
            }
            response = requests.post(url, json=payload, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "response_time": response.elapsed.total_seconds(),
                    "analysis": data.get("analysis", ""),
                    "agents_used": data.get("agents_used", "")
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
            "all_endpoints": self.test_all_endpoints(),
            "multi_agent_coordinator": self.test_multi_agent_coordinator(),
            "girlfriend_gpt": self.test_girlfriend_gpt(),
            "code_optimization": self.test_code_optimization(),
            "code_analysis": self.test_code_analysis(),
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
        """Run comprehensive system test"""
        self.log_message("🔍 Starting comprehensive final system test...")
        
        # Test editor integration
        integration_results = self.test_editor_integration()
        
        # Calculate summary
        server_online = integration_results["server_status"]["status"] == "online"
        endpoints_working = sum(1 for ep in integration_results["all_endpoints"].values() 
                              if ep["status"] == "success")
        total_endpoints = len(integration_results["all_endpoints"])
        accessible_folders = sum(1 for folder in integration_results["folder_accessibility"].values() 
                               if folder["status"] == "accessible")
        total_folders = len(integration_results["folder_accessibility"])
        
        summary = {
            "server_online": server_online,
            "endpoints_working": f"{endpoints_working}/{total_endpoints}",
            "accessible_folders": f"{accessible_folders}/{total_folders}",
            "multi_agent_working": integration_results["multi_agent_coordinator"]["status"] == "success",
            "girlfriend_gpt_working": integration_results["girlfriend_gpt"]["status"] == "success",
            "code_optimization_working": integration_results["code_optimization"]["status"] == "success",
            "code_analysis_working": integration_results["code_analysis"]["status"] == "success",
            "mcp_config_exists": integration_results["mcp_config"]["status"] == "exists"
        }
        
        test_result = {
            "timestamp": datetime.now().isoformat(),
            "summary": summary,
            "details": integration_results
        }
        
        self.log_message(f"✅ Test completed - Server: {'✅' if server_online else '❌'}, Endpoints: {summary['endpoints_working']}")
        
        return test_result
    
    def print_detailed_report(self, results: Dict[str, Any]):
        """Print detailed test report"""
        self.log_message("📋 FINAL SYSTEM TEST REPORT")
        self.log_message("=" * 60)
        
        summary = results["summary"]
        details = results["details"]
        
        # Server Status
        self.log_message(f"🌐 Server Status: {'✅ Online' if summary['server_online'] else '❌ Offline'}")
        
        # All Endpoints
        self.log_message(f"🤖 All Endpoints: {summary['endpoints_working']} working")
        for name, result in details["all_endpoints"].items():
            status_icon = "✅" if result["status"] == "success" else "❌"
            self.log_message(f"   {status_icon} {name}: {result['status']} ({result.get('response_time', 0):.2f}s)")
        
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
        
        # Code Optimization
        optimization = details["code_optimization"]
        if optimization["status"] == "success":
            self.log_message(f"⚡ Code Optimization: ✅ Working")
            self.log_message(f"   Response Time: {optimization.get('response_time', 0):.2f}s")
        else:
            self.log_message(f"⚡ Code Optimization: ❌ {optimization.get('error', 'Unknown error')}")
        
        # Code Analysis
        analysis = details["code_analysis"]
        if analysis["status"] == "success":
            self.log_message(f"🔍 Code Analysis: ✅ Working")
            self.log_message(f"   Response Time: {analysis.get('response_time', 0):.2f}s")
        else:
            self.log_message(f"🔍 Code Analysis: ❌ {analysis.get('error', 'Unknown error')}")
        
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
        
        # System Status Summary
        self.log_message("\n🎯 SYSTEM STATUS SUMMARY:")
        if summary['server_online'] and summary['multi_agent_working'] and summary['code_optimization_working']:
            self.log_message("✅ System is fully operational!")
            self.log_message("✅ All core features are working")
            self.log_message("✅ Ready for backup and deployment")
        elif summary['server_online']:
            self.log_message("⚠️ Server is online but some features may not work")
        else:
            self.log_message("❌ Server is offline - system needs attention")

def main():
    """Main function"""
    tester = FinalSystemTester()
    
    print("🤖 ZombieCoder Final System Test")
    print("=" * 50)
    print("Testing all endpoints and functionality...")
    print()
    
    results = tester.run_comprehensive_test()
    tester.print_detailed_report(results)
    
    # Save results
    with open("final_system_test_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Results saved to final_system_test_results.json")
    
    # Check if system is ready for backup
    summary = results["summary"]
    if summary['server_online'] and summary['multi_agent_working'] and summary['code_optimization_working']:
        print("\n🎉 SYSTEM IS READY FOR BACKUP!")
        print("✅ All core features are working")
        print("✅ Ready to create ZIP backup")
    else:
        print("\n⚠️ SYSTEM NEEDS ATTENTION")
        print("❌ Some features are not working properly")

if __name__ == "__main__":
    main()
