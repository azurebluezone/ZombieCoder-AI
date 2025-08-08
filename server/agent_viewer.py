#!/usr/bin/env python3
"""
🎯 ZombieCoder AI - Dynamic Agent Viewer
=========================================
View all agents, their status, and dynamic routing information
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Any
import yaml

# Add server directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database_config import db_config
from provider_manager import get_provider_router

class AgentViewer:
    def __init__(self):
        self.db_config = db_config
        self.provider_router = get_provider_router()
        self.agents_dir = os.path.join(os.path.dirname(__file__), 'ai', 'agents')
        
    def get_all_agents(self) -> Dict[str, Any]:
        """Get all agents from registry and database"""
        agents = {
            'registry_agents': self._get_registry_agents(),
            'database_agents': self._get_database_agents(),
            'active_agents': self._get_active_agents(),
            'agent_memory': self._get_agent_memory(),
            'total_count': 0
        }
        
        # Count total agents
        agents['total_count'] = len(agents['registry_agents']) + len(agents['database_agents'])
        return agents
    
    def _get_registry_agents(self) -> List[Dict]:
        """Get agents from registry.yaml"""
        registry_path = os.path.join(self.agents_dir, 'registry.yaml')
        agents = []
        
        try:
            with open(registry_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                
            for agent in data.get('agents', []):
                agents.append({
                    'name': agent['name'],
                    'description': agent.get('description', ''),
                    'type': 'registry',
                    'voice_enabled': agent.get('voice_enabled', False),
                    'config_path': agent.get('config', ''),
                    'personality_path': agent.get('personality', ''),
                    'status': 'active'
                })
        except Exception as e:
            print(f"❌ Error loading registry agents: {e}")
            
        return agents
    
    def _get_database_agents(self) -> List[Dict]:
        """Get agents from database"""
        agents = []
        
        try:
            conn = self.db_config.get_mysql_connection('modelsraver')
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, name, description, type, config, is_active, created_at
                FROM agents
                ORDER BY created_at DESC
            """)
            
            for row in cursor.fetchall():
                agents.append({
                    'id': row[0],
                    'name': row[1],
                    'description': row[2] or '',
                    'type': row[3] or 'general',
                    'config': json.loads(row[4]) if row[4] else {},
                    'is_active': bool(row[5]),
                    'created_at': row[6].isoformat() if row[6] else '',
                    'status': 'active' if row[5] else 'inactive'
                })
                
            conn.close()
        except Exception as e:
            print(f"❌ Error loading database agents: {e}")
            
        return agents
    
    def _get_active_agents(self) -> List[Dict]:
        """Get currently active agents"""
        active_agents = []
        
        # Get registry agents
        registry_agents = self._get_registry_agents()
        for agent in registry_agents:
            if agent['status'] == 'active':
                active_agents.append(agent)
        
        # Get database agents
        db_agents = self._get_database_agents()
        for agent in db_agents:
            if agent['is_active']:
                active_agents.append(agent)
                
        return active_agents
    
    def _get_agent_memory(self) -> Dict[str, Any]:
        """Get agent memory information"""
        memory_info = {
            'total_agents_with_memory': 0,
            'memory_files': [],
            'memory_size': 0
        }
        
        try:
            # Check agent memory directory
            memory_dir = os.path.join(os.path.dirname(__file__), 'storage', 'agents_memory')
            if os.path.exists(memory_dir):
                for file in os.listdir(memory_dir):
                    if file.endswith('_memory.json'):
                        file_path = os.path.join(memory_dir, file)
                        file_size = os.path.getsize(file_path)
                        
                        memory_info['memory_files'].append({
                            'agent_name': file.replace('_memory.json', ''),
                            'file_size': file_size,
                            'file_path': file_path
                        })
                        memory_info['memory_size'] += file_size
                        
                memory_info['total_agents_with_memory'] = len(memory_info['memory_files'])
        except Exception as e:
            print(f"❌ Error getting agent memory: {e}")
            
        return memory_info
    
    def get_fallback_report(self) -> Dict[str, Any]:
        """Get comprehensive fallback report"""
        router = self.provider_router
        
        return {
            'active_providers': router.active_providers,
            'fallback_chain': router.fallback_chain,
            'total_providers': len(router.providers),
            'provider_status': {
                'active': len([p for p in router.providers.values() if p.status == 'active']),
                'inactive': len([p for p in router.providers.values() if p.status == 'inactive']),
                'error': len([p for p in router.providers.values() if p.status == 'error']),
                'maintenance': len([p for p in router.providers.values() if p.status == 'maintenance'])
            },
            'smart_routing': {
                'free_providers': [p for p in router.active_providers if router.providers[p].is_free],
                'paid_providers': [p for p in router.active_providers if not router.providers[p].is_free],
                'fallback_providers': [p for p in router.active_providers if router.providers[p].type == 'fallback']
            }
        }
    
    def display_agent_summary(self):
        """Display comprehensive agent summary"""
        print("🎯 ZombieCoder AI - Agent Summary")
        print("=" * 60)
        
        agents = self.get_all_agents()
        fallback = self.get_fallback_report()
        
        print(f"📊 Total Agents: {agents['total_count']}")
        print(f"✅ Active Agents: {len(agents['active_agents'])}")
        print(f"🧠 Agents with Memory: {agents['agent_memory']['total_agents_with_memory']}")
        print(f"💾 Total Memory Size: {agents['agent_memory']['memory_size']} bytes")
        print()
        
        print("🤖 Registry Agents:")
        for agent in agents['registry_agents']:
            status_emoji = "✅" if agent['status'] == 'active' else "❌"
            voice_emoji = "🎤" if agent['voice_enabled'] else "🔇"
            print(f"  {status_emoji} {agent['name']} - {agent['description']} {voice_emoji}")
        
        print()
        print("🗄️ Database Agents:")
        for agent in agents['database_agents']:
            status_emoji = "✅" if agent['is_active'] else "❌"
            print(f"  {status_emoji} {agent['name']} - {agent['description']}")
        
        print()
        print("🔄 Fallback System:")
        print(f"  📡 Active Providers: {len(fallback['active_providers'])}")
        print(f"  🔗 Fallback Chain: {' → '.join(fallback['fallback_chain'])}")
        print(f"  🆓 Free Providers: {len(fallback['smart_routing']['free_providers'])}")
        print(f"  💰 Paid Providers: {len(fallback['smart_routing']['paid_providers'])}")
        
        print()
        print("📈 Provider Status:")
        for status, count in fallback['provider_status'].items():
            emoji = "✅" if status == 'active' else "⚠️" if status == 'maintenance' else "❌"
            print(f"  {emoji} {status.title()}: {count}")
        
        print("=" * 60)

def main():
    """Main function"""
    viewer = AgentViewer()
    viewer.display_agent_summary()

if __name__ == "__main__":
    main()
