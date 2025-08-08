#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Admin Control Panel Test Script
10-second interval switching test
"""

import time
import requests
import subprocess
import threading
import json
import os
from datetime import datetime
from typing import Dict, List, Any

class AdminControlTester:
    def __init__(self):
        self.base_url = "http://localhost:3000"
        self.main_server_url = "http://localhost:5000"
        self.voice_server_url = "http://localhost:5001"
        self.test_interval = 10  # seconds
        self.running = False
        self.test_results = []
        
    def log_message(self, message: str, level: str = "INFO"):
        """Log message with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {level}: {message}")
        
    def check_server_status(self, url: str, name: str) -> Dict[str, Any]:
        """Check if server is running"""
        try:
            response = requests.get(url, timeout=5)
            return {
                "name": name,
                "url": url,
                "status": "online" if response.status_code == 200 else "error",
                "response_time": response.elapsed.total_seconds(),
                "status_code": response.status_code
            }
        except requests.exceptions.RequestException as e:
            return {
                "name": name,
                "url": url,
                "status": "offline",
                "error": str(e),
                "response_time": None,
                "status_code": None
            }
    
    def test_admin_panel_routes(self) -> List[Dict[str, Any]]:
        """Test admin panel routes"""
        routes = [
            "/",
            "/admin",
            "/admin/dashboard",
            "/admin/multi-agent",
            "/admin/providers",
            "/api/admin-sidebar",
            "/api/providers",
            "/api/settings"
        ]
        
        results = []
        for route in routes:
            try:
                url = f"{self.base_url}{route}"
                response = requests.get(url, timeout=5)
                results.append({
                    "route": route,
                    "status": "success" if response.status_code == 200 else "error",
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds()
                })
            except requests.exceptions.RequestException as e:
                results.append({
                    "route": route,
                    "status": "error",
                    "error": str(e),
                    "status_code": None,
                    "response_time": None
                })
        
        return results
    
    def test_main_server_endpoints(self) -> List[Dict[str, Any]]:
        """Test main server endpoints"""
        endpoints = [
            "/",
            "/health",
            "/api/vscode/agents",
            "/api/vscode/chat",
            "/api/providers/status",
            "/api/editor/models"
        ]
        
        results = []
        for endpoint in endpoints:
            try:
                url = f"{self.main_server_url}{endpoint}"
                response = requests.get(url, timeout=5)
                results.append({
                    "endpoint": endpoint,
                    "status": "success" if response.status_code == 200 else "error",
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds()
                })
            except requests.exceptions.RequestException as e:
                results.append({
                    "endpoint": endpoint,
                    "status": "error",
                    "error": str(e),
                    "status_code": None,
                    "response_time": None
                })
        
        return results
    
    def test_multi_agent_coordinator(self) -> Dict[str, Any]:
        """Test Multi-Agent Coordinator"""
        try:
            url = f"{self.main_server_url}/api/vscode/chat"
            payload = {
                "message": "কোড অপটিমাইজেশন করো",
                "agent": "multi_agent_coordinator"
            }
            response = requests.post(url, json=payload, timeout=10)
            
            return {
                "status": "success" if response.status_code == 200 else "error",
                "status_code": response.status_code,
                "response_time": response.elapsed.total_seconds(),
                "response_data": response.json() if response.status_code == 200 else None
            }
        except requests.exceptions.RequestException as e:
            return {
                "status": "error",
                "error": str(e),
                "status_code": None,
                "response_time": None,
                "response_data": None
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
            
            return {
                "status": "success" if response.status_code == 200 else "error",
                "status_code": response.status_code,
                "response_time": response.elapsed.total_seconds(),
                "response_data": response.json() if response.status_code == 200 else None
            }
        except requests.exceptions.RequestException as e:
            return {
                "status": "error",
                "error": str(e),
                "status_code": None,
                "response_time": None,
                "response_data": None
            }
    
    def run_single_test(self) -> Dict[str, Any]:
        """Run a single comprehensive test"""
        self.log_message("🔍 Starting comprehensive system test...")
        
        # Check server status
        servers = [
            (self.base_url, "Admin Panel"),
            (self.main_server_url, "Main Server"),
            (self.voice_server_url, "Voice Server")
        ]
        
        server_results = []
        for url, name in servers:
            result = self.check_server_status(url, name)
            server_results.append(result)
            self.log_message(f"📊 {name}: {result['status']}")
        
        # Test admin panel routes
        self.log_message("🔗 Testing admin panel routes...")
        admin_routes = self.test_admin_panel_routes()
        
        # Test main server endpoints
        self.log_message("🔗 Testing main server endpoints...")
        server_endpoints = self.test_main_server_endpoints()
        
        # Test Multi-Agent Coordinator
        self.log_message("🤖 Testing Multi-Agent Coordinator...")
        coordinator_test = self.test_multi_agent_coordinator()
        
        # Test Girlfriend GPT
        self.log_message("💕 Testing Girlfriend GPT...")
        girlfriend_test = self.test_girlfriend_gpt()
        
        # Compile results
        test_result = {
            "timestamp": datetime.now().isoformat(),
            "servers": server_results,
            "admin_routes": admin_routes,
            "server_endpoints": server_endpoints,
            "coordinator_test": coordinator_test,
            "girlfriend_test": girlfriend_test
        }
        
        # Calculate summary
        online_servers = sum(1 for s in server_results if s['status'] == 'online')
        successful_routes = sum(1 for r in admin_routes if r['status'] == 'success')
        successful_endpoints = sum(1 for e in server_endpoints if e['status'] == 'success')
        
        summary = {
            "servers_online": f"{online_servers}/{len(server_results)}",
            "admin_routes_working": f"{successful_routes}/{len(admin_routes)}",
            "server_endpoints_working": f"{successful_endpoints}/{len(server_endpoints)}",
            "coordinator_working": coordinator_test['status'] == 'success',
            "girlfriend_working": girlfriend_test['status'] == 'success'
        }
        
        test_result["summary"] = summary
        
        self.log_message(f"✅ Test completed - Servers: {summary['servers_online']}, Routes: {summary['admin_routes_working']}")
        
        return test_result
    
    def run_continuous_test(self):
        """Run continuous tests with 10-second intervals"""
        self.log_message("🚀 Starting continuous admin control test...")
        self.log_message(f"⏰ Test interval: {self.test_interval} seconds")
        self.log_message("Press Ctrl+C to stop")
        
        self.running = True
        test_count = 0
        
        try:
            while self.running:
                test_count += 1
                self.log_message(f"🔄 Test #{test_count} starting...")
                
                result = self.run_single_test()
                self.test_results.append(result)
                
                # Save results to file
                with open("admin_control_test_results.json", "w", encoding="utf-8") as f:
                    json.dump(self.test_results, f, indent=2, ensure_ascii=False)
                
                # Print summary
                summary = result["summary"]
                self.log_message(f"📊 Summary: {summary}")
                
                # Wait for next test
                if self.running:
                    self.log_message(f"⏳ Waiting {self.test_interval} seconds for next test...")
                    time.sleep(self.test_interval)
                    
        except KeyboardInterrupt:
            self.log_message("🛑 Test stopped by user")
            self.running = False
        
        self.log_message(f"📈 Total tests completed: {test_count}")
        self.log_message("💾 Results saved to admin_control_test_results.json")
    
    def print_final_report(self):
        """Print final test report"""
        if not self.test_results:
            self.log_message("❌ No test results available")
            return
        
        self.log_message("📋 FINAL TEST REPORT")
        self.log_message("=" * 50)
        
        total_tests = len(self.test_results)
        successful_tests = sum(1 for r in self.test_results if r["summary"]["servers_online"].split("/")[0] == r["summary"]["servers_online"].split("/")[1])
        
        self.log_message(f"Total Tests: {total_tests}")
        self.log_message(f"Successful Tests: {successful_tests}")
        self.log_message(f"Success Rate: {(successful_tests/total_tests)*100:.1f}%")
        
        # Latest test summary
        latest = self.test_results[-1]
        self.log_message(f"\nLatest Test Results:")
        self.log_message(f"Servers: {latest['summary']['servers_online']}")
        self.log_message(f"Admin Routes: {latest['summary']['admin_routes_working']}")
        self.log_message(f"Server Endpoints: {latest['summary']['server_endpoints_working']}")
        self.log_message(f"Coordinator: {'✅' if latest['summary']['coordinator_working'] else '❌'}")
        self.log_message(f"Girlfriend GPT: {'✅' if latest['summary']['girlfriend_working'] else '❌'}")

def main():
    """Main function"""
    tester = AdminControlTester()
    
    print("🤖 ZombieCoder Admin Control Test")
    print("=" * 40)
    print("1. Single Test")
    print("2. Continuous Test (10s intervals)")
    print("3. Exit")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        result = tester.run_single_test()
        print("\n" + "="*50)
        tester.print_final_report()
        
    elif choice == "2":
        tester.run_continuous_test()
        tester.print_final_report()
        
    elif choice == "3":
        print("👋 Goodbye!")
        
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()
