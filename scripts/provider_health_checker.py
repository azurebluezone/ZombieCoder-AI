#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Provider Health Checker for ZombieCoder
২৫টি ফলব্যাক প্রোভাইডারের হেলথ চেক
"""

import requests
import json
import time
import logging
import subprocess
import platform
from typing import Dict, List, Optional
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ProviderHealthChecker:
    """প্রোভাইডার হেলথ চেকার"""
    
    def __init__(self):
        self.providers = self.load_provider_config()
        self.health_results = {}
    
    def load_provider_config(self) -> Dict:
        """প্রোভাইডার কনফিগ লোড করে"""
        return {
            # Local Providers
            "ollama": {
                "type": "local",
                "url": "http://localhost:11434/api/tags",
                "timeout": 5,
                "priority": 1
            },
            "lmstudio": {
                "type": "local", 
                "url": "http://localhost:1234/v1/models",
                "timeout": 5,
                "priority": 2
            },
            "whisper": {
                "type": "local",
                "check": "whisper_installed",
                "priority": 3
            },
            "coqui_tts": {
                "type": "local",
                "check": "coqui_installed", 
                "priority": 4
            },
            "google_tts": {
                "type": "local",
                "check": "gtts_installed",
                "priority": 5
            },
            
            # Cloud Providers
            "openai": {
                "type": "cloud",
                "url": "https://api.openai.com/v1/models",
                "timeout": 10,
                "priority": 6,
                "requires_key": True
            },
            "anthropic": {
                "type": "cloud", 
                "url": "https://api.anthropic.com/v1/models",
                "timeout": 10,
                "priority": 7,
                "requires_key": True
            },
            "huggingface": {
                "type": "cloud",
                "url": "https://api-inference.huggingface.co/models",
                "timeout": 10,
                "priority": 8,
                "requires_key": True
            },
            "together_ai": {
                "type": "cloud",
                "url": "https://api.together.xyz/v1/models",
                "timeout": 10,
                "priority": 9,
                "requires_key": True
            },
            "groq": {
                "type": "cloud",
                "url": "https://api.groq.com/openai/v1/models",
                "timeout": 10,
                "priority": 10,
                "requires_key": True
            },
            
            # Specialized Providers
            "weather": {
                "type": "api",
                "url": "https://api.openweathermap.org/data/2.5/weather",
                "timeout": 5,
                "priority": 11
            },
            "news": {
                "type": "api",
                "url": "https://newsapi.org/v2/top-headlines",
                "timeout": 5,
                "priority": 12
            },
            "currency": {
                "type": "api",
                "url": "https://api.exchangerate-api.com/v4/latest/USD",
                "timeout": 5,
                "priority": 13
            },
            "wikipedia": {
                "type": "api",
                "url": "https://en.wikipedia.org/api/rest_v1/page/summary",
                "timeout": 5,
                "priority": 14
            },
            "books": {
                "type": "api",
                "url": "https://www.googleapis.com/books/v1/volumes",
                "timeout": 5,
                "priority": 15
            },
            
            # Additional Local Models
            "codellama": {
                "type": "local",
                "check": "ollama_model",
                "model": "codellama:latest",
                "priority": 16
            },
            "mistral": {
                "type": "local", 
                "check": "ollama_model",
                "model": "mistral:latest",
                "priority": 17
            },
            "llama3": {
                "type": "local",
                "check": "ollama_model", 
                "model": "llama3.1:8b",
                "priority": 18
            },
            "deepseek": {
                "type": "local",
                "check": "ollama_model",
                "model": "deepseek-r1:8b", 
                "priority": 19
            },
            "qwen": {
                "type": "local",
                "check": "ollama_model",
                "model": "qwen2.5-coder:1.5b-base",
                "priority": 20
            },
            
            # Embedding Models
            "nomic_embed": {
                "type": "local",
                "check": "ollama_model",
                "model": "nomic-embed-text:latest",
                "priority": 21
            },
            "all_minilm": {
                "type": "local",
                "check": "ollama_model", 
                "model": "all-minilm:latest",
                "priority": 22
            },
            
            # Voice Models
            "whisper_large": {
                "type": "local",
                "check": "whisper_model",
                "model": "large",
                "priority": 23
            },
            "whisper_medium": {
                "type": "local",
                "check": "whisper_model",
                "model": "medium", 
                "priority": 24
            },
            "coqui_voice": {
                "type": "local",
                "check": "coqui_voice",
                "priority": 25
            }
        }
    
    def check_http_provider(self, provider_name: str, config: Dict) -> Dict:
        """HTTP প্রোভাইডার চেক করে"""
        try:
            response = requests.get(
                config["url"], 
                timeout=config["timeout"]
            )
            
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "response_time": response.elapsed.total_seconds(),
                    "priority": config["priority"]
                }
            else:
                return {
                    "status": "unhealthy",
                    "error": f"HTTP {response.status_code}",
                    "priority": config["priority"]
                }
                
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "priority": config["priority"]
            }
    
    def check_ollama_model(self, provider_name: str, config: Dict) -> Dict:
        """Ollama মডেল চেক করে"""
        try:
            response = requests.get(
                "http://localhost:11434/api/tags",
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                models = [model["name"] for model in data.get("models", [])]
                
                if config["model"] in models:
                    return {
                        "status": "healthy",
                        "model": config["model"],
                        "priority": config["priority"]
                    }
                else:
                    return {
                        "status": "unhealthy",
                        "error": f"Model {config['model']} not found",
                        "priority": config["priority"]
                    }
            else:
                return {
                    "status": "unhealthy",
                    "error": "Ollama not running",
                    "priority": config["priority"]
                }
                
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "priority": config["priority"]
            }
    
    def check_whisper_model(self, provider_name: str, config: Dict) -> Dict:
        """Whisper মডেল চেক করে"""
        try:
            import whisper
            model = whisper.load_model(config["model"])
            return {
                "status": "healthy",
                "model": config["model"],
                "priority": config["priority"]
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "priority": config["priority"]
            }
    
    def check_coqui_voice(self, provider_name: str, config: Dict) -> Dict:
        """Coqui TTS চেক করে"""
        try:
            from TTS.api import TTS
            tts = TTS()
            return {
                "status": "healthy",
                "priority": config["priority"]
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "priority": config["priority"]
            }
    
    def check_local_installation(self, provider_name: str, config: Dict) -> Dict:
        """লোকাল ইনস্টলেশন চেক করে"""
        try:
            if config["check"] == "whisper_installed":
                import whisper
                return {
                    "status": "healthy",
                    "priority": config["priority"]
                }
            elif config["check"] == "coqui_installed":
                from TTS.api import TTS
                return {
                    "status": "healthy",
                    "priority": config["priority"]
                }
            elif config["check"] == "gtts_installed":
                from gtts import gTTS
                return {
                    "status": "healthy",
                    "priority": config["priority"]
                }
            else:
                return {
                    "status": "unknown",
                    "error": f"Unknown check: {config['check']}",
                    "priority": config["priority"]
                }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "priority": config["priority"]
            }
    
    def check_provider(self, provider_name: str, config: Dict) -> Dict:
        """প্রোভাইডার চেক করে"""
        logger.info(f"Checking provider: {provider_name}")
        
        if config["type"] == "local":
            if "check" in config:
                if config["check"] == "ollama_model":
                    return self.check_ollama_model(provider_name, config)
                elif config["check"] == "whisper_model":
                    return self.check_whisper_model(provider_name, config)
                elif config["check"] == "coqui_voice":
                    return self.check_coqui_voice(provider_name, config)
                else:
                    return self.check_local_installation(provider_name, config)
            elif "url" in config:
                return self.check_http_provider(provider_name, config)
        elif config["type"] in ["cloud", "api"]:
            return self.check_http_provider(provider_name, config)
        
        return {
            "status": "unknown",
            "error": "Unknown provider type",
            "priority": config["priority"]
        }
    
    def check_all_providers(self) -> Dict:
        """সব প্রোভাইডার চেক করে"""
        logger.info("Starting provider health check...")
        
        for provider_name, config in self.providers.items():
            try:
                result = self.check_provider(provider_name, config)
                result["provider"] = provider_name
                result["type"] = config["type"]
                self.health_results[provider_name] = result
                
                status_icon = "✅" if result["status"] == "healthy" else "❌"
                logger.info(f"{status_icon} {provider_name}: {result['status']}")
                
            except Exception as e:
                logger.error(f"Error checking {provider_name}: {e}")
                self.health_results[provider_name] = {
                    "provider": provider_name,
                    "status": "error",
                    "error": str(e),
                    "type": config["type"],
                    "priority": config["priority"]
                }
        
        return self.health_results
    
    def get_healthy_providers(self) -> List[str]:
        """সুস্থ প্রোভাইডারগুলো পেতে"""
        healthy = []
        for provider_name, result in self.health_results.items():
            if result["status"] == "healthy":
                healthy.append(provider_name)
        return healthy
    
    def get_fallback_order(self) -> List[str]:
        """ফলব্যাক অর্ডার পেতে"""
        healthy_providers = []
        for provider_name, result in self.health_results.items():
            if result["status"] == "healthy":
                healthy_providers.append((provider_name, result["priority"]))
        
        # Sort by priority (lower number = higher priority)
        healthy_providers.sort(key=lambda x: x[1])
        return [provider for provider, _ in healthy_providers]
    
    def save_results(self, filename: str = "provider_health_results.json"):
        """রেজাল্ট সেভ করে"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    "timestamp": time.time(),
                    "total_providers": len(self.providers),
                    "healthy_providers": len(self.get_healthy_providers()),
                    "fallback_order": self.get_fallback_order(),
                    "results": self.health_results
                }, f, ensure_ascii=False, indent=2)
            logger.info(f"Results saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving results: {e}")

def main():
    """মেইন ফাংশন"""
    print("🏥 ZombieCoder Provider Health Checker")
    print("=" * 60)
    
    checker = ProviderHealthChecker()
    
    # Check all providers
    print("🔍 Checking 25 fallback providers...")
    results = checker.check_all_providers()
    
    # Summary
    healthy_count = len(checker.get_healthy_providers())
    total_count = len(checker.providers)
    
    print(f"\n📊 Health Check Summary:")
    print(f"✅ Healthy providers: {healthy_count}/{total_count}")
    print(f"❌ Unhealthy providers: {total_count - healthy_count}")
    
    # Show fallback order
    fallback_order = checker.get_fallback_order()
    print(f"\n🔄 Fallback Order (Top 10):")
    for i, provider in enumerate(fallback_order[:10], 1):
        print(f"  {i}. {provider}")
    
    # Show unhealthy providers
    unhealthy = []
    for provider_name, result in results.items():
        if result["status"] != "healthy":
            unhealthy.append(f"{provider_name}: {result.get('error', 'Unknown error')}")
    
    if unhealthy:
        print(f"\n❌ Unhealthy Providers:")
        for provider in unhealthy[:5]:  # Show first 5
            print(f"  - {provider}")
        if len(unhealthy) > 5:
            print(f"  ... and {len(unhealthy) - 5} more")
    
    # Save results
    checker.save_results()
    
    print(f"\n🎉 Health check completed!")
    print(f"📁 Results saved to: provider_health_results.json")

if __name__ == "__main__":
    main()
