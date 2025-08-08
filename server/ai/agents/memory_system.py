import os
import json
from typing import Optional, Any
from datetime import datetime
import time

class MemoryManager:
    def __init__(self, base_dir: str = 'storage'):
        self.agent_memory_dir = os.path.join(base_dir, 'agents_memory')
        self.fallback_memory_dir = os.path.join(base_dir, 'fallback_memory')
        os.makedirs(self.agent_memory_dir, exist_ok=True)
        os.makedirs(self.fallback_memory_dir, exist_ok=True)

    def _get_memory_path(self, name: str, is_agent: bool = True) -> str:
        directory = self.agent_memory_dir if is_agent else self.fallback_memory_dir
        return os.path.join(directory, f'{name}_memory.json')

    def get(self, name: str, user_input: str, is_agent: bool = True) -> Optional[Any]:
        """Retrieve answer from memory for a given agent/provider and user input."""
        path = self._get_memory_path(name, is_agent)
        if not os.path.exists(path):
            return None
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data.get(user_input)

    def set(self, name: str, user_input: str, answer: Any, is_agent: bool = True):
        """Store answer in memory for a given agent/provider and user input."""
        path = self._get_memory_path(name, is_agent)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = {}
        data[user_input] = answer
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def has(self, name: str, user_input: str, is_agent: bool = True) -> bool:
        """Check if memory has an answer for a given agent/provider and user input."""
        path = self._get_memory_path(name, is_agent)
        if not os.path.exists(path):
            return False
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return user_input in data

    def get_all(self, name: str, is_agent: bool = True) -> dict:
        """Get all memory for a given agent/provider."""
        path = self._get_memory_path(name, is_agent)
        if not os.path.exists(path):
            return {}
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def create_agent_memory(self, agent_name: str) -> bool:
        """Create memory file for an agent if it doesn't exist"""
        try:
            memory_file = os.path.join(self.agent_memory_dir, f"{agent_name}_memory.json")

            if not os.path.exists(memory_file):
                initial_memory = {
                    "agent_name": agent_name,
                    "created_at": datetime.now().isoformat(),
                    "conversation_history": [],
                    "context_window": [],
                    "usage_stats": {
                        "total_conversations": 0,
                        "total_messages": 0,
                        "last_used": None,
                        "memory_size": 0
                    },
                    "personality": {
                        "description": "",
                        "specializations": [],
                        "response_style": "friendly"
                    }
                }

                with open(memory_file, 'w', encoding='utf-8') as f:
                    json.dump(initial_memory, f, indent=2, ensure_ascii=False)

                print(f"💾 Created memory for agent: {agent_name}")
                return True

            return True
        except Exception as e:
            print(f"❌ Error creating memory for {agent_name}: {e}")
            return False

    def add_conversation(self, agent_name: str, user_message: str, agent_response: str) -> bool:
        """Add a conversation to agent memory"""
        try:
            # Create memory if it doesn't exist
            self.create_agent_memory(agent_name)

            memory_file = os.path.join(self.agent_memory_dir, f"{agent_name}_memory.json")

            with open(memory_file, 'r', encoding='utf-8') as f:
                memory = json.load(f)

            # Add conversation
            conversation = {
                "timestamp": datetime.now().isoformat(),
                "user_message": user_message,
                "agent_response": agent_response,
                "session_id": f"session_{int(time.time())}"
            }

            memory["conversation_history"].append(conversation)

            # Update stats
            memory["usage_stats"]["total_conversations"] += 1
            memory["usage_stats"]["total_messages"] += 2  # user + agent
            memory["usage_stats"]["last_used"] = datetime.now().isoformat()
            memory["usage_stats"]["memory_size"] = len(memory["conversation_history"])

            # Keep only last 50 conversations
            if len(memory["conversation_history"]) > 50:
                memory["conversation_history"] = memory["conversation_history"][-50:]

            # Save updated memory
            with open(memory_file, 'w', encoding='utf-8') as f:
                json.dump(memory, f, indent=2, ensure_ascii=False)

            return True
        except Exception as e:
            print(f"❌ Error adding conversation for {agent_name}: {e}")
            return False
