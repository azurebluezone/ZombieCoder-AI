#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fallback Chain Manager for ZombieCoder
ফলব্যাক চেইন অনুযায়ী মডেল সিলেক্ট করে
"""

import json
import logging
import time
from typing import Dict, List, Optional, Tuple
from pathlib import Path

logger = logging.getLogger(__name__)

class FallbackManager:
    """ফলব্যাক চেইন ম্যানেজার"""
    
    def __init__(self, config_path: str = "server/config/fallback.json"):
        self.config_path = Path(config_path)
        self.fallback_chains = self.load_fallback_config()
        self.model_performance = {}
    
    def load_fallback_config(self) -> Dict:
        """ফলব্যাক কনফিগ লোড করে"""
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                logger.warning(f"Fallback config not found at {self.config_path}")
                return self.get_default_fallback_config()
        except Exception as e:
            logger.error(f"Error loading fallback config: {e}")
            return self.get_default_fallback_config()
    
    def get_default_fallback_config(self) -> Dict:
        """ডিফল্ট ফলব্যাক কনফিগ"""
        return {
            "coding": ["phind-codellama:34b", "codellama:latest", "deepseek-r1:8b"],
            "general": ["llama3.1:8b", "mistral:latest", "deepseek-r1:8b"],
            "stt": ["whisper", "whisper-large"],
            "tts": ["coqui-tts", "gtts"],
            "embedding": ["nomic-embed-text:latest"]
        }
    
    def get_fallback_chain(self, task_type: str) -> List[str]:
        """টাস্ক টাইপের জন্য ফলব্যাক চেইন পেতে"""
        return self.fallback_chains.get(task_type, self.fallback_chains.get("general", []))
    
    def select_best_model(self, task_type: str, available_models: List[str]) -> Optional[str]:
        """সবচেয়ে ভালো মডেল সিলেক্ট করে"""
        fallback_chain = self.get_fallback_chain(task_type)
        
        # Check performance for each model in fallback chain
        for model_name in fallback_chain:
            if model_name in available_models:
                performance = self.get_model_performance(model_name)
                if performance.get('success_rate', 0) > 50:  # Only use models with >50% success rate
                    return model_name
        
        # If no model in fallback chain is available, use first available model
        if available_models:
            return available_models[0]
        
        return None
    
    def get_model_performance(self, model_name: str) -> Dict:
        """মডেল পারফরম্যান্স পেতে"""
        return self.model_performance.get(model_name, {
            "success_rate": 100,
            "avg_response_time": 0,
            "total_requests": 0
        })
    
    def update_model_performance(self, model_name: str, success: bool, response_time: float):
        """মডেল পারফরম্যান্স আপডেট করে"""
        if model_name not in self.model_performance:
            self.model_performance[model_name] = {
                "success_rate": 100,
                "avg_response_time": 0,
                "total_requests": 0
            }
        
        perf = self.model_performance[model_name]
        perf["total_requests"] += 1
        
        if success:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1) + 100) / perf["total_requests"]
        else:
            perf["success_rate"] = (perf["success_rate"] * (perf["total_requests"] - 1)) / perf["total_requests"]
        
        if response_time > 0:
            perf["avg_response_time"] = (perf["avg_response_time"] * (perf["total_requests"] - 1) + response_time) / perf["total_requests"]
    
    def execute_with_fallback(self, task_type: str, prompt: str, available_models: List[str], 
                            execute_func) -> Tuple[str, str, float]:
        """ফলব্যাক চেইন দিয়ে এক্সিকিউট করে"""
        fallback_chain = self.get_fallback_chain(task_type)
        start_time = time.time()
        
        # Try each model in fallback chain
        for model_name in fallback_chain:
            if model_name in available_models:
                try:
                    logger.info(f"Trying model: {model_name} for task: {task_type}")
                    
                    # Execute with current model
                    result = execute_func(model_name, prompt)
                    
                    # Calculate response time
                    response_time = time.time() - start_time
                    
                    # Update performance
                    self.update_model_performance(model_name, True, response_time)
                    
                    logger.info(f"Success with model: {model_name}")
                    return result, model_name, response_time
                    
                except Exception as e:
                    logger.warning(f"Model {model_name} failed: {e}")
                    response_time = time.time() - start_time
                    self.update_model_performance(model_name, False, response_time)
                    continue
        
        # If all models in fallback chain failed, try any available model
        for model_name in available_models:
            if model_name not in fallback_chain:
                try:
                    logger.info(f"Trying fallback model: {model_name}")
                    
                    result = execute_func(model_name, prompt)
                    response_time = time.time() - start_time
                    
                    self.update_model_performance(model_name, True, response_time)
                    
                    logger.info(f"Success with fallback model: {model_name}")
                    return result, model_name, response_time
                    
                except Exception as e:
                    logger.warning(f"Fallback model {model_name} failed: {e}")
                    response_time = time.time() - start_time
                    self.update_model_performance(model_name, False, response_time)
                    continue
        
        # All models failed
        raise Exception(f"All models failed for task: {task_type}")
    
    def get_available_models_for_task(self, task_type: str, all_models: List[str]) -> List[str]:
        """টাস্কের জন্য উপলব্ধ মডেলগুলো পেতে"""
        fallback_chain = self.get_fallback_chain(task_type)
        available_models = []
        
        # First add models from fallback chain
        for model in fallback_chain:
            if model in all_models:
                available_models.append(model)
        
        # Then add other models
        for model in all_models:
            if model not in available_models:
                available_models.append(model)
        
        return available_models
    
    def get_performance_summary(self) -> Dict:
        """সব মডেলের পারফরম্যান্স সামারি পেতে"""
        summary = {
            "total_models": len(self.model_performance),
            "models": {}
        }
        
        for model_name, perf in self.model_performance.items():
            summary["models"][model_name] = {
                "success_rate": perf.get("success_rate", 0),
                "avg_response_time": perf.get("avg_response_time", 0),
                "total_requests": perf.get("total_requests", 0)
            }
        
        return summary

# Global fallback manager instance
fallback_manager = FallbackManager()

def get_fallback_manager() -> FallbackManager:
    """Global fallback manager instance পেতে"""
    return fallback_manager
