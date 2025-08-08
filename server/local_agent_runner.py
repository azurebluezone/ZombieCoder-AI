#!/usr/bin/env python3
"""
🎯 ZombieCoder AI - Local Agent Runner
======================================
Run all agents using local servers
"""

import json
import os
import sys
import time
import requests
from datetime import datetime
from typing import Dict, List, Any
import yaml

# Add server directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database_config import db_config
from provider_manager import get_provider_router

class LocalAgentRunner:
    def __init__(self):
        self.db_config = db_config
        self.provider_router = get_provider_router()
        self.agents_dir = os.path.join(os.path.dirname(__file__), 'ai', 'agents')
        self.main_server_url = "http://localhost:5000"
        self.mcp_url = "http://localhost:5001"
        self.voice_url = "http://localhost:5001"
        
    def test_all_agents(self):
        """Test all agents with local servers"""
        print("🎯 Starting Local Agent Runner")
        print("=" * 60)
        
        # Check server status
        self._check_server_status()
        
        # Get all agents
        agents = self._get_all_agents()
        
        # Test questions for different agent types
        test_questions = {
            'instruct': [
                "আমাকে বাংলায় একটি সহজ গল্প বলুন",
                "পাইথন প্রোগ্রামিং এর বেসিক কি কি?"
            ],
            'blog_writer_bn': [
                "একটি বাংলা ব্লগ পোস্ট লিখুন",
                "টেকনোলজি নিয়ে একটি আর্টিকেল লিখুন"
            ],
            'girlfriend_gpt': [
                "আজ আমার দিনটা কেমন যাচ্ছে জানতে চাই",
                "আমাকে একটি সুন্দর মেসেজ দিন"
            ],
            'procoder': [
                "পাইথনে একটি ফিবোনাচি ফাংশন লিখুন",
                "HTML CSS দিয়ে একটি বাটন তৈরি করুন"
            ],
            'creative_writer': [
                "একটি কবিতা লিখুন",
                "একটি ছোট গল্প লিখুন"
            ],
            'business_agent': [
                "একটি ব্যবসার পরিকল্পনা তৈরি করুন",
                "মার্কেটিং স্ট্র্যাটেজি বলুন"
            ],
            'learning_agent': [
                "গণিত শেখার সহজ উপায় কি?",
                "ইংরেজি শেখার টিপস দিন"
            ],
            'translation_agent': [
                "Translate: Hello, how are you?",
                "Translate: I love programming"
            ],
            'db_analyzer': [
                "ডাটাবেস অপটিমাইজেশন টিপস দিন",
                "SQL কুয়েরি অপটিমাইজেশন"
            ],
            'relationship_agent': [
                "পরিবারের সাথে সম্পর্ক উন্নত করার উপায়",
                "বন্ধুত্ব বজায় রাখার টিপস"
            ],
            'security_agent': [
                "পাসওয়ার্ড নিরাপত্তা টিপস",
                "অনলাইন নিরাপত্তা গাইড"
            ],
            'sms_reply': [
                "একটি SMS রিপ্লাই লিখুন",
                "শুভেচ্ছা SMS লিখুন"
            ]
        }
        
        print(f"📊 Testing {len(agents)} agents with local servers...")
        print()
        
        successful_agents = 0
        total_tests = 0
        
        for agent in agents:
            agent_name = agent['name']
            print(f"🤖 Testing Agent: {agent_name}")
            print("-" * 40)
            
            # Get questions for this agent
            questions = test_questions.get(agent_name, [
                "আপনি কি কাজ করছেন?",
                "আপনার বিশেষত্ব কি?"
            ])
            
            agent_success = 0
            
            for i, question in enumerate(questions, 1):
                print(f"  📝 Test {i}: {question}")
                
                try:
                    # Test the agent
                    response = self._test_agent(agent_name, question)
                    
                    if "Error" not in response and "HTTP Error" not in response:
                        print(f"    ✅ Response: {response[:100]}...")
                        agent_success += 1
                        successful_agents += 1
                    else:
                        print(f"    ❌ Error: {response}")
                    
                    total_tests += 1
                    
                except Exception as e:
                    print(f"    ❌ Exception: {e}")
                    total_tests += 1
                
                time.sleep(1)  # Small delay between tests
            
            if agent_success > 0:
                print(f"  ✅ Agent {agent_name}: {agent_success}/{len(questions)} tests passed")
            else:
                print(f"  ❌ Agent {agent_name}: All tests failed")
            
            print()
        
        # Generate summary
        self._generate_summary(successful_agents, total_tests, len(agents))
    
    def _check_server_status(self):
        """Check if all servers are running"""
        print("🔍 Checking server status...")
        
        servers = {
            "Main Server": self.main_server_url,
            "MCP Dispatcher": self.mcp_url,
            "Voice Server": self.voice_url
        }
        
        for name, url in servers.items():
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    print(f"  ✅ {name}: Running")
                else:
                    print(f"  ⚠️ {name}: Status {response.status_code}")
            except Exception as e:
                print(f"  ❌ {name}: Not running ({e})")
        
        print()
    
    def _get_all_agents(self) -> List[Dict]:
        """Get all agents from registry"""
        agents = []
        
        try:
            registry_path = os.path.join(self.agents_dir, 'registry.yaml')
            with open(registry_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                
            for agent in data.get('agents', []):
                agents.append({
                    'name': agent['name'],
                    'description': agent.get('description', ''),
                    'type': 'registry',
                    'voice_enabled': agent.get('voice_enabled', False)
                })
        except Exception as e:
            print(f"❌ Error loading agents: {e}")
            
        return agents
    
    def _test_agent(self, agent_name: str, question: str) -> str:
        """Test a specific agent with a question"""
        try:
            # Use the main server's chat endpoint
            url = f"{self.main_server_url}/api/vscode/chat"
            
            payload = {
                "message": question,
                "agent": agent_name,
                "user_id": "local_test_user",
                "session_id": f"local_session_{agent_name}_{int(time.time())}"
            }
            
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                return data.get('response', 'No response')
            else:
                return f"HTTP Error: {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            return f"Connection Error: {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _generate_summary(self, successful_agents: int, total_tests: int, total_agents: int):
        """Generate test summary"""
        print("📊 Local Agent Test Summary")
        print("=" * 60)
        
        success_rate = (successful_agents / total_tests * 100) if total_tests > 0 else 0
        
        print(f"🤖 Total Agents: {total_agents}")
        print(f"✅ Successful Tests: {successful_agents}")
        print(f"📝 Total Tests: {total_tests}")
        print(f"📈 Success Rate: {success_rate:.1f}%")
        
        if success_rate >= 80:
            print("🎉 Excellent! Most agents are working properly.")
        elif success_rate >= 60:
            print("👍 Good! Most agents are working with some issues.")
        elif success_rate >= 40:
            print("⚠️ Fair! Some agents are working.")
        else:
            print("❌ Poor! Most agents are not working.")
        
        print("=" * 60)

def main():
    """Main function"""
    runner = LocalAgentRunner()
    runner.test_all_agents()

if __name__ == "__main__":
    main()
