#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama Provider for ZombieCoder
"""

import requests
import json
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

class OllamaProvider:
    """Ollama local model provider"""
    
    def __init__(self, host: str = "http://localhost:11434"):
        self.host = host
        self.available_models = []
        self.load_models()
    
    def load_models(self):
        """Load available models from Ollama"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                self.available_models = [model['name'] for model in data.get('models', [])]
                logger.info(f"Loaded {len(self.available_models)} Ollama models: {self.available_models}")
            else:
                logger.warning(f"Failed to load Ollama models: {response.status_code}")
        except Exception as e:
            logger.error(f"Error loading Ollama models: {e}")
    
    def generate(self, prompt: str, model: str = "mistral", **kwargs) -> Optional[str]:
        """Generate response using Ollama"""
        try:
            # Use the specified model or fallback to mistral
            if model not in self.available_models:
                if "mistral" in self.available_models:
                    model = "mistral"
                elif self.available_models:
                    model = self.available_models[0]
                else:
                    return "No available models"
            
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": False
            }
            
            # Add additional parameters
            if 'temperature' in kwargs:
                payload['temperature'] = kwargs['temperature']
            if 'max_tokens' in kwargs:
                payload['num_predict'] = kwargs['max_tokens']
            
            response = requests.post(
                f"{self.host}/api/generate",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get('response', '')
            else:
                logger.error(f"Ollama API error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error generating with Ollama: {e}")
            return None
    
    def chat(self, messages: list, model: str = "mistral", **kwargs) -> Optional[str]:
        """Chat with Ollama model"""
        try:
            # Convert messages to prompt
            prompt = ""
            for message in messages:
                role = message.get('role', 'user')
                content = message.get('content', '')
                if role == 'user':
                    prompt += f"User: {content}\n"
                elif role == 'assistant':
                    prompt += f"Assistant: {content}\n"
                elif role == 'system':
                    prompt += f"System: {content}\n"
            
            return self.generate(prompt, model, **kwargs)
            
        except Exception as e:
            logger.error(f"Error in Ollama chat: {e}")
            return None
    
    def is_available(self) -> bool:
        """Check if Ollama is available"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def get_models(self) -> list:
        """Get available models"""
        return self.available_models.copy()

# Global Ollama provider instance
ollama_provider = OllamaProvider()

def get_ollama_response(prompt: str, model: str = "mistral") -> str:
    """Get response from Ollama"""
    response = ollama_provider.generate(prompt, model)
    return response if response else "Sorry, I couldn't generate a response right now."

def get_ollama_chat_response(messages: list, model: str = "mistral") -> str:
    """Get chat response from Ollama"""
    response = ollama_provider.chat(messages, model)
    return response if response else "Sorry, I couldn't generate a response right now."
