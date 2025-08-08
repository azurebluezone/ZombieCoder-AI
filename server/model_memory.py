#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Model Memory Manager for ZombieCoder
প্রতিটি মডেলের জন্য আলাদা মেমোরি স্পেস
"""

import json
import os
import time
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

logger = logging.getLogger(__name__)

class ModelMemory:
    """মডেল মেমোরি ম্যানেজার"""
    
    def __init__(self, memory_dir: str = "memory/model_memory"):
        self.memory_dir = Path(memory_dir)
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        self.models = {}
        self.load_model_memories()
    
    def load_model_memories(self):
        """সব মডেল মেমোরি লোড করে"""
        try:
            for memory_file in self.memory_dir.glob("*.json"):
                model_name = memory_file.stem
                with open(memory_file, 'r', encoding='utf-8') as f:
                    self.models[model_name] = json.load(f)
                logger.info(f"Loaded memory for model: {model_name}")
        except Exception as e:
            logger.error(f"Error loading model memories: {e}")
    
    def get_model_memory(self, model_name: str) -> Dict:
        """মডেলের মেমোরি পেতে"""
        if model_name not in self.models:
            self.models[model_name] = {
                "name": model_name,
                "conversations": [],
                "context": [],
                "last_used": datetime.now().isoformat(),
                "total_interactions": 0,
                "created_at": datetime.now().isoformat(),
                "performance": {
                    "avg_response_time": 0,
                    "success_rate": 100,
                    "total_requests": 0
                }
            }
        return self.models[model_name]
    
    def add_conversation(self, model_name: str, user_input: str, model_response: str, 
                        response_time: float = 0, success: bool = True):
        """মডেল কনভারসেশন যোগ করে"""
        memory = self.get_model_memory(model_name)
        
        conversation = {
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "model_response": model_response,
            "response_time": response_time,
            "success": success,
            "session_id": f"session_{int(time.time())}"
        }
        
        memory["conversations"].append(conversation)
        memory["last_used"] = datetime.now().isoformat()
        memory["total_interactions"] += 1
        
        # Update performance metrics
        perf = memory["performance"]
        perf["total_requests"] += 1
        
        if success:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1) + 100) / perf["total_requests"]
        else:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1)) / perf["total_requests"]
        
        if response_time > 0:
            perf["avg_response_time"] = (perf["avg_response_time"] * (perf["total_requests"] - 1) + response_time) / perf["total_requests"]
        
        # মেমোরি সাইজ কন্ট্রোল (সর্বোচ্চ 200 কনভারসেশন)
        if len(memory["conversations"]) > 200:
            memory["conversations"] = memory["conversations"][-200:]
        
        self.save_model_memory(model_name)
        logger.info(f"Added conversation to {model_name} memory")
    
    def add_context(self, model_name: str, context: Dict):
        """মডেল কনটেক্সট যোগ করে"""
        memory = self.get_model_memory(model_name)
        
        context_entry = {
            "timestamp": datetime.now().isoformat(),
            "context": context
        }
        
        memory["context"].append(context_entry)
        
        # কনটেক্সট সাইজ কন্ট্রোল (সর্বোচ্চ 100 এন্ট্রি)
        if len(memory["context"]) > 100:
            memory["context"] = memory["context"][-100:]
        
        self.save_model_memory(model_name)
    
    def get_recent_conversations(self, model_name: str, limit: int = 10) -> List[Dict]:
        """মডেলের সাম্প্রতিক কনভারসেশনগুলো পেতে"""
        memory = self.get_model_memory(model_name)
        return memory["conversations"][-limit:]
    
    def get_model_context(self, model_name: str) -> List[Dict]:
        """মডেলের কনটেক্সট পেতে"""
        memory = self.get_model_memory(model_name)
        return memory["context"]
    
    def save_model_memory(self, model_name: str):
        """মডেল মেমোরি সেভ করে"""
        try:
            memory_file = self.memory_dir / f"{model_name}.json"
            with open(memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.models[model_name], f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Error saving model memory: {e}")
    
    def get_model_stats(self, model_name: str) -> Dict:
        """মডেল স্ট্যাটিসটিক্স পেতে"""
        memory = self.get_model_memory(model_name)
        return {
            "name": model_name,
            "total_interactions": memory["total_interactions"],
            "conversations_count": len(memory["conversations"]),
            "context_count": len(memory["context"]),
            "last_used": memory["last_used"],
            "created_at": memory["created_at"],
            "performance": memory["performance"]
        }
    
    def get_all_models_stats(self) -> List[Dict]:
        """সব মডেলের স্ট্যাটিসটিক্স পেতে"""
        stats = []
        for model_name in self.models:
            stats.append(self.get_model_stats(model_name))
        return stats
    
    def clear_model_memory(self, model_name: str):
        """মডেল মেমোরি মুছে ফেলে"""
        if model_name in self.models:
            del self.models[model_name]
            memory_file = self.memory_dir / f"{model_name}.json"
            if memory_file.exists():
                memory_file.unlink()
            logger.info(f"Cleared memory for model: {model_name}")
    
    def get_model_performance(self, model_name: str) -> Dict:
        """মডেল পারফরম্যান্স পেতে"""
        memory = self.get_model_memory(model_name)
        return memory["performance"]
    
    def update_model_performance(self, model_name: str, response_time: float, success: bool):
        """মডেল পারফরম্যান্স আপডেট করে"""
        memory = self.get_model_memory(model_name)
        perf = memory["performance"]
        
        perf["total_requests"] += 1
        
        if success:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1) + 100) / perf["total_requests"]
        else:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1)) / perf["total_requests"]
        
        if response_time > 0:
            perf["avg_response_time"] = (perf["avg_response_time"] * (perf["total_requests"] - 1) + response_time) / perf["total_requests"]
        
        self.save_model_memory(model_name)

# Global model memory instance
model_memory = ModelMemory()

def get_model_memory_instance() -> ModelMemory:
    """Global model memory instance পেতে"""
    return model_memory
