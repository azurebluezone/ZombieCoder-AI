#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Agent Memory System for ZombieCoder
লোকাল এজেন্টদের জন্য মেমোরি সিস্টেম
"""

import json
import os
import time
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

logger = logging.getLogger(__name__)

class AgentMemory:
    """এজেন্ট মেমোরি সিস্টেম"""
    
    def __init__(self, memory_dir: str = "memory/agent_memory"):
        self.memory_dir = Path(memory_dir)
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        self.agents = {}
        self.load_agents()
    
    def load_agents(self):
        """সব এজেন্ট লোড করে"""
        try:
            for agent_file in self.memory_dir.glob("*.json"):
                agent_name = agent_file.stem
                with open(agent_file, 'r', encoding='utf-8') as f:
                    self.agents[agent_name] = json.load(f)
                logger.info(f"Loaded agent memory: {agent_name}")
        except Exception as e:
            logger.error(f"Error loading agents: {e}")
    
    def get_agent_memory(self, agent_name: str) -> Dict:
        """এজেন্টের মেমোরি পেতে"""
        if agent_name not in self.agents:
            self.agents[agent_name] = {
                "name": agent_name,
                "conversations": [],
                "context": [],
                "last_used": datetime.now().isoformat(),
                "total_interactions": 0,
                "created_at": datetime.now().isoformat()
            }
        return self.agents[agent_name]
    
    def add_conversation(self, agent_name: str, user_message: str, agent_response: str):
        """কনভারসেশন যোগ করে"""
        memory = self.get_agent_memory(agent_name)
        
        conversation = {
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "agent_response": agent_response,
            "session_id": f"session_{int(time.time())}"
        }
        
        memory["conversations"].append(conversation)
        memory["last_used"] = datetime.now().isoformat()
        memory["total_interactions"] += 1
        
        # মেমোরি সাইজ কন্ট্রোল (সর্বোচ্চ 100 কনভারসেশন)
        if len(memory["conversations"]) > 100:
            memory["conversations"] = memory["conversations"][-100:]
        
        self.save_agent_memory(agent_name)
        logger.info(f"Added conversation to {agent_name} memory")
    
    def add_context(self, agent_name: str, context: Dict):
        """কনটেক্সট যোগ করে"""
        memory = self.get_agent_memory(agent_name)
        
        context_entry = {
            "timestamp": datetime.now().isoformat(),
            "context": context
        }
        
        memory["context"].append(context_entry)
        
        # কনটেক্সট সাইজ কন্ট্রোল (সর্বোচ্চ 50 এন্ট্রি)
        if len(memory["context"]) > 50:
            memory["context"] = memory["context"][-50:]
        
        self.save_agent_memory(agent_name)
    
    def get_recent_conversations(self, agent_name: str, limit: int = 5) -> List[Dict]:
        """সাম্প্রতিক কনভারসেশনগুলো পেতে"""
        memory = self.get_agent_memory(agent_name)
        return memory["conversations"][-limit:]
    
    def get_agent_context(self, agent_name: str) -> List[Dict]:
        """এজেন্টের কনটেক্সট পেতে"""
        memory = self.get_agent_memory(agent_name)
        return memory["context"]
    
    def save_agent_memory(self, agent_name: str):
        """এজেন্ট মেমোরি সেভ করে"""
        try:
            memory_file = self.memory_dir / f"{agent_name}.json"
            with open(memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.agents[agent_name], f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Error saving agent memory: {e}")
    
    def get_agent_stats(self, agent_name: str) -> Dict:
        """এজেন্ট স্ট্যাটিসটিক্স পেতে"""
        memory = self.get_agent_memory(agent_name)
        return {
            "name": agent_name,
            "total_interactions": memory["total_interactions"],
            "conversations_count": len(memory["conversations"]),
            "context_count": len(memory["context"]),
            "last_used": memory["last_used"],
            "created_at": memory["created_at"]
        }
    
    def get_all_agents_stats(self) -> List[Dict]:
        """সব এজেন্টের স্ট্যাটিসটিক্স পেতে"""
        stats = []
        for agent_name in self.agents:
            stats.append(self.get_agent_stats(agent_name))
        return stats
    
    def clear_agent_memory(self, agent_name: str):
        """এজেন্ট মেমোরি মুছে ফেলে"""
        if agent_name in self.agents:
            del self.agents[agent_name]
            memory_file = self.memory_dir / f"{agent_name}.json"
            if memory_file.exists():
                memory_file.unlink()
            logger.info(f"Cleared memory for agent: {agent_name}")

# Global memory instance
agent_memory = AgentMemory()

def get_agent_memory_instance() -> AgentMemory:
    """Global memory instance পেতে"""
    return agent_memory
