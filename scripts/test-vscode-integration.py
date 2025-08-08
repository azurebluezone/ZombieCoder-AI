#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZombieCoder VS Code Integration Testing
Comprehensive testing for VS Code extension and server integration
"""

import requests
import json
import time
import sys
import os
from datetime import datetime

class VSCodeIntegrationTester:
    def __init__(self):
        self.server_url = "http://localhost:5000"
        self.test_results = []
        
    def test_server_status(self):
        """Test server status endpoint"""
        print("🔍 Testing server status...")
        try:
            response = requests.get(f"{self.server_url}/api/vscode/status", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'ready':
                    print(f"✅ Server status: {data.get('message')}")
                    print(f"📊 Providers available: {data.get('providers_count', 0)}")
                    return True
                else:
                    print(f"❌ Server not ready: {data.get('message')}")
                    return False
            else:
                print(f"❌ Server status failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Server status error: {e}")
            return False
            
    def test_agents_endpoint(self):
        """Test agents endpoint"""
        print("🤖 Testing agents endpoint...")
        try:
            response = requests.get(f"{self.server_url}/api/vscode/agents", timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('agents'):
                    agents = data['agents']
                    print(f"✅ Agents endpoint working ({len(agents)} agents available)")
                    for agent in agents:
                        print(f"   - {agent['name']}: {agent['description']}")
                    return True
                else:
                    print("❌ Agents endpoint returned invalid data")
                    return False
            else:
                print(f"❌ Agents endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Agents endpoint error: {e}")
            return False
            
    def test_chat_endpoint(self):
        """Test chat endpoint"""
        print("💬 Testing chat endpoint...")
        try:
            test_data = {
                "message": "Hello, this is a test message from VS Code integration testing.",
                "agent": "assistant",
                "context": {
                    "file_path": "test.py",
                    "language": "python",
                    "workspace_path": "/test/workspace"
                }
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/chat", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Chat endpoint working")
                    print(f"📝 Response length: {len(data.get('response', ''))} characters")
                    return True
                else:
                    print(f"❌ Chat endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Chat endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Chat endpoint error: {e}")
            return False
            
    def test_analyze_endpoint(self):
        """Test analyze endpoint"""
        print("🔍 Testing analyze endpoint...")
        try:
            test_code = """
def calculate_fibonacci(n):
    if n <= 1:
        return n
    return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)

# Test the function
result = calculate_fibonacci(10)
print(result)
"""
            
            test_data = {
                "code": test_code,
                "file_path": "fibonacci.py",
                "language": "python",
                "agent": "reviewer"
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/analyze", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Analyze endpoint working")
                    print(f"📝 Analysis length: {len(data.get('analysis', ''))} characters")
                    return True
                else:
                    print(f"❌ Analyze endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Analyze endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Analyze endpoint error: {e}")
            return False
            
    def test_generate_docs_endpoint(self):
        """Test generate docs endpoint"""
        print("📚 Testing generate docs endpoint...")
        try:
            test_code = """
class Calculator:
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def get_history(self):
        return self.history
"""
            
            test_data = {
                "code": test_code,
                "file_path": "calculator.py",
                "language": "python",
                "agent": "coder"
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/generate-docs", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Generate docs endpoint working")
                    print(f"📝 Documentation length: {len(data.get('documentation', ''))} characters")
                    return True
                else:
                    print(f"❌ Generate docs endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Generate docs endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Generate docs endpoint error: {e}")
            return False
            
    def test_optimize_endpoint(self):
        """Test optimize endpoint"""
        print("⚡ Testing optimize endpoint...")
        try:
            test_code = """
def slow_function(n):
    result = 0
    for i in range(n):
        for j in range(n):
            result += i * j
    return result
"""
            
            test_data = {
                "code": test_code,
                "file_path": "slow_function.py",
                "language": "python",
                "agent": "coder"
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/optimize", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Optimize endpoint working")
                    print(f"📝 Optimized code length: {len(data.get('optimized_code', ''))} characters")
                    return True
                else:
                    print(f"❌ Optimize endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Optimize endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Optimize endpoint error: {e}")
            return False
            
    def test_fix_endpoint(self):
        """Test fix endpoint"""
        print("🔧 Testing fix endpoint...")
        try:
            test_code = """
def buggy_function(a, b)
    if a > b
        return a
    else
        return b
"""
            
            test_data = {
                "code": test_code,
                "file_path": "buggy_function.py",
                "language": "python",
                "agent": "fixer"
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/fix", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Fix endpoint working")
                    print(f"📝 Fixed code length: {len(data.get('fixed_code', ''))} characters")
                    return True
                else:
                    print(f"❌ Fix endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Fix endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Fix endpoint error: {e}")
            return False
            
    def test_explain_endpoint(self):
        """Test explain endpoint"""
        print("📝 Testing explain endpoint...")
        try:
            test_code = """
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)
"""
            
            test_data = {
                "code": test_code,
                "file_path": "quicksort.py",
                "language": "python",
                "agent": "explainer"
            }
            
            response = requests.post(f"{self.server_url}/api/vscode/explain", 
                                  json=test_data, timeout=30)
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Explain endpoint working")
                    print(f"📝 Explanation length: {len(data.get('explanation', ''))} characters")
                    return True
                else:
                    print(f"❌ Explain endpoint failed: {data.get('error')}")
                    return False
            else:
                print(f"❌ Explain endpoint failed: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Explain endpoint error: {e}")
            return False
            
    def run_all_tests(self):
        """Run all integration tests"""
        print("🧪 Starting ZombieCoder VS Code Integration Tests")
        print("=" * 60)
        print(f"📅 Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🌐 Server URL: {self.server_url}")
        print()
        
        tests = [
            ("Server Status", self.test_server_status),
            ("Agents Endpoint", self.test_agents_endpoint),
            ("Chat Endpoint", self.test_chat_endpoint),
            ("Analyze Endpoint", self.test_analyze_endpoint),
            ("Generate Docs Endpoint", self.test_generate_docs_endpoint),
            ("Optimize Endpoint", self.test_optimize_endpoint),
            ("Fix Endpoint", self.test_fix_endpoint),
            ("Explain Endpoint", self.test_explain_endpoint)
        ]
        
        passed = 0
        failed = 0
        
        for test_name, test_func in tests:
            print(f"\n{'='*20} {test_name} {'='*20}")
            try:
                if test_func():
                    passed += 1
                    self.test_results.append((test_name, "PASSED"))
                else:
                    failed += 1
                    self.test_results.append((test_name, "FAILED"))
            except Exception as e:
                failed += 1
                self.test_results.append((test_name, f"ERROR: {e}"))
                print(f"❌ Test error: {e}")
                
        # Print summary
        print("\n" + "="*60)
        print("📊 TEST SUMMARY")
        print("="*60)
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"📈 Success Rate: {(passed/(passed+failed)*100):.1f}%")
        
        if failed == 0:
            print("\n🎉 All tests passed! VS Code integration is working perfectly!")
        else:
            print(f"\n⚠️ {failed} test(s) failed. Please check the server and try again.")
            
        # Save results to file
        self.save_results()
        
        return failed == 0
        
    def save_results(self):
        """Save test results to file"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"vscode_integration_test_results_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("ZombieCoder VS Code Integration Test Results\n")
            f.write("=" * 50 + "\n")
            f.write(f"Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Server URL: {self.server_url}\n\n")
            
            for test_name, result in self.test_results:
                f.write(f"{test_name}: {result}\n")
                
        print(f"\n📄 Results saved to: {filename}")

def main():
    tester = VSCodeIntegrationTester()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "status":
            tester.test_server_status()
        elif command == "agents":
            tester.test_agents_endpoint()
        elif command == "chat":
            tester.test_chat_endpoint()
        elif command == "analyze":
            tester.test_analyze_endpoint()
        elif command == "docs":
            tester.test_generate_docs_endpoint()
        elif command == "optimize":
            tester.test_optimize_endpoint()
        elif command == "fix":
            tester.test_fix_endpoint()
        elif command == "explain":
            tester.test_explain_endpoint()
        else:
            print("Usage: python test-vscode-integration.py [status|agents|chat|analyze|docs|optimize|fix|explain]")
    else:
        success = tester.run_all_tests()
        sys.exit(0 if success else 1)

if __name__ == "__main__":
    main() 