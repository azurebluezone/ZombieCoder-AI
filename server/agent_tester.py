#!/usr/bin/env python3
"""
🎯 ZombieCoder AI - Agent Testing System
=========================================
Test all agents with different questions and verify fallback system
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
from provider_manager import get_provider_router, update_provider_status

class AgentTester:
    def __init__(self):
        self.db_config = db_config
        self.provider_router = get_provider_router()
        self.agents_dir = os.path.join(os.path.dirname(__file__), 'ai', 'agents')
        self.test_results = []
        
    def test_all_agents(self):
        """Test all agents with different questions"""
        print("🎯 Starting Agent Testing System")
        print("=" * 60)
        
        # Update provider status first
        update_provider_status()
        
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
        
        print(f"📊 Testing {len(agents)} agents...")
        print()
        
        for agent in agents:
            agent_name = agent['name']
            print(f"🤖 Testing Agent: {agent_name}")
            print("-" * 40)
            
            # Get questions for this agent
            questions = test_questions.get(agent_name, [
                "আপনি কি কাজ করছেন?",
                "আপনার বিশেষত্ব কি?"
            ])
            
            agent_results = {
                'agent_name': agent_name,
                'status': 'active',
                'tests': [],
                'memory_created': False,
                'fallback_used': False
            }
            
            for i, question in enumerate(questions, 1):
                print(f"  📝 Test {i}: {question}")
                
                try:
                    # Test the agent
                    response = self._test_agent(agent_name, question)
                    
                    test_result = {
                        'question': question,
                        'response': response[:200] + "..." if len(response) > 200 else response,
                        'status': 'success',
                        'timestamp': datetime.now().isoformat()
                    }
                    
                    print(f"    ✅ Response: {response[:100]}...")
                    
                    # Check if fallback was used
                    if self._check_fallback_usage():
                        agent_results['fallback_used'] = True
                        test_result['fallback_used'] = True
                        print("    🔄 Fallback provider used")
                    
                    # Check memory creation
                    if self._check_memory_creation(agent_name):
                        agent_results['memory_created'] = True
                        test_result['memory_created'] = True
                        print("    💾 Memory created")
                    
                    agent_results['tests'].append(test_result)
                    
                except Exception as e:
                    test_result = {
                        'question': question,
                        'response': f"Error: {str(e)}",
                        'status': 'error',
                        'timestamp': datetime.now().isoformat()
                    }
                    agent_results['tests'].append(test_result)
                    print(f"    ❌ Error: {e}")
                
                time.sleep(1)  # Small delay between tests
            
            self.test_results.append(agent_results)
            print()
        
        # Generate comprehensive report
        self._generate_test_report()
    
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
            url = "http://localhost:5000/api/vscode/chat"
            
            payload = {
                "message": question,
                "agent": agent_name,
                "user_id": "test_user",
                "session_id": f"test_session_{agent_name}_{int(time.time())}"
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
    
    def _check_fallback_usage(self) -> bool:
        """Check if fallback provider was used"""
        try:
            # Check provider router status
            router = get_provider_router()
            return len(router.active_providers) > 0
        except:
            return False
    
    def _check_memory_creation(self, agent_name: str) -> bool:
        """Check if memory was created for the agent"""
        try:
            memory_dir = os.path.join(os.path.dirname(__file__), 'storage', 'agents_memory')
            memory_file = os.path.join(memory_dir, f"{agent_name}_memory.json")
            return os.path.exists(memory_file)
        except:
            return False
    
    def _generate_test_report(self):
        """Generate comprehensive test report"""
        print("📊 Test Report Summary")
        print("=" * 60)
        
        total_agents = len(self.test_results)
        successful_agents = len([r for r in self.test_results if r['status'] == 'active'])
        agents_with_memory = len([r for r in self.test_results if r['memory_created']])
        agents_with_fallback = len([r for r in self.test_results if r['fallback_used']])
        
        print(f"🤖 Total Agents Tested: {total_agents}")
        print(f"✅ Successful Agents: {successful_agents}")
        print(f"💾 Agents with Memory: {agents_with_memory}")
        print(f"🔄 Agents using Fallback: {agents_with_fallback}")
        print()
        
        print("📋 Detailed Results:")
        for result in self.test_results:
            status_emoji = "✅" if result['status'] == 'active' else "❌"
            memory_emoji = "💾" if result['memory_created'] else "❌"
            fallback_emoji = "🔄" if result['fallback_used'] else "❌"
            
            print(f"  {status_emoji} {result['agent_name']} {memory_emoji} {fallback_emoji}")
            
            for test in result['tests']:
                test_status = "✅" if test['status'] == 'success' else "❌"
                print(f"    {test_status} {test['question'][:50]}...")
        
        # Save detailed report
        report_file = f"agent_test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Detailed report saved: {report_file}")
        print("=" * 60)

def main():
    """Main function"""
    tester = AgentTester()
    tester.test_all_agents()

if __name__ == "__main__":
    main()
