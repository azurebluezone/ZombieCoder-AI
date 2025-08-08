#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Model Detection Script for ZombieCoder
Windows এবং Linux এর জন্য মডেল ডিটেকশন
"""

import os
import sys
import json
import subprocess
import platform
import requests
import logging
from pathlib import Path
from typing import Dict, List, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModelDetector:
    """মডেল ডিটেক্টর ক্লাস"""
    
    def __init__(self):
        self.system = platform.system().lower()
        self.models = []
        
    def detect_ollama_models(self) -> List[Dict]:
        """Ollama মডেল ডিটেক্ট করে"""
        try:
            # Check if ollama is installed
            result = subprocess.run(['ollama', 'list'], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                models = []
                
                for line in lines:
                    if line.strip():
                        parts = line.split()
                        if len(parts) >= 2:
                            model_name = parts[0]
                            model_type = self._classify_model(model_name)
                            models.append({
                                "name": model_name,
                                "type": model_type,
                                "provider": "ollama",
                                "status": "available"
                            })
                
                logger.info(f"Found {len(models)} Ollama models")
                return models
            else:
                logger.warning("Ollama not available or not running")
                return []
                
        except Exception as e:
            logger.error(f"Error detecting Ollama models: {e}")
            return []
    
    def detect_whisper_models(self) -> List[Dict]:
        """Whisper মডেল ডিটেক্ট করে"""
        whisper_models = []
        
        # Common Whisper model paths
        whisper_paths = [
            "~/.cache/whisper",
            "C:/Users/*/AppData/Local/whisper",
            "/usr/local/share/whisper"
        ]
        
        for path in whisper_paths:
            expanded_path = Path(path).expanduser()
            if expanded_path.exists():
                for model_file in expanded_path.glob("*.pt"):
                    model_name = model_file.stem
                    whisper_models.append({
                        "name": model_name,
                        "type": "stt",
                        "provider": "whisper",
                        "status": "available",
                        "path": str(model_file)
                    })
        
        logger.info(f"Found {len(whisper_models)} Whisper models")
        return whisper_models
    
    def detect_local_models(self) -> List[Dict]:
        """লোকাল মডেল ফাইল ডিটেক্ট করে"""
        local_models = []
        
        # Common model directories
        model_dirs = [
            "models",
            "~/.local/share/models",
            "C:/Users/*/AppData/Local/models"
        ]
        
        model_extensions = ['.gguf', '.bin', '.safetensors', '.pt', '.pth']
        
        for dir_path in model_dirs:
            expanded_path = Path(dir_path).expanduser()
            if expanded_path.exists():
                for model_file in expanded_path.rglob("*"):
                    if model_file.suffix.lower() in model_extensions:
                        model_name = model_file.stem
                        model_type = self._classify_model(model_name)
                        local_models.append({
                            "name": model_name,
                            "type": model_type,
                            "provider": "local",
                            "status": "available",
                            "path": str(model_file)
                        })
        
        logger.info(f"Found {len(local_models)} local model files")
        return local_models
    
    def _classify_model(self, model_name: str) -> str:
        """মডেলের টাইপ ক্লাসিফাই করে"""
        model_name_lower = model_name.lower()
        
        # Coding models
        coding_keywords = ['code', 'coder', 'programming', 'dev', 'coding', 'phind', 'codellama']
        if any(keyword in model_name_lower for keyword in coding_keywords):
            return "coding"
        
        # STT models
        stt_keywords = ['whisper', 'stt', 'speech']
        if any(keyword in model_name_lower for keyword in stt_keywords):
            return "stt"
        
        # TTS models
        tts_keywords = ['tts', 'speech', 'voice']
        if any(keyword in model_name_lower for keyword in tts_keywords):
            return "tts"
        
        # General models
        general_keywords = ['llama', 'mistral', 'gpt', 'general', 'chat']
        if any(keyword in model_name_lower for keyword in general_keywords):
            return "general"
        
        return "general"  # Default
    
    def detect_all_models(self) -> List[Dict]:
        """সব মডেল ডিটেক্ট করে"""
        all_models = []
        
        # Detect different types of models
        all_models.extend(self.detect_ollama_models())
        all_models.extend(self.detect_whisper_models())
        all_models.extend(self.detect_local_models())
        
        # Remove duplicates
        seen_names = set()
        unique_models = []
        for model in all_models:
            if model["name"] not in seen_names:
                seen_names.add(model["name"])
                unique_models.append(model)
        
        self.models = unique_models
        logger.info(f"Total unique models found: {len(unique_models)}")
        return unique_models
    
    def save_to_json(self, filename: str = "detected_models.json"):
        """মডেল লিস্ট JSON ফাইলে সেভ করে"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    "system": self.system,
                    "timestamp": self._get_timestamp(),
                    "models": self.models
                }, f, ensure_ascii=False, indent=2)
            logger.info(f"Models saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving models: {e}")
    
    def send_to_server(self, server_url: str = "http://localhost:5000") -> bool:
        """মডেল লিস্ট সার্ভারে পাঠায়"""
        try:
            payload = {
                "system": self.system,
                "timestamp": self._get_timestamp(),
                "models": self.models
            }
            
            response = requests.post(
                f"{server_url}/api/register-models",
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                logger.info("Models successfully registered with server")
                return True
            else:
                logger.error(f"Server returned {response.status_code}: {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error sending models to server: {e}")
            return False
    
    def _get_timestamp(self) -> str:
        """বর্তমান টাইমস্ট্যাম্প পেতে"""
        from datetime import datetime
        return datetime.now().isoformat()

def main():
    """মেইন ফাংশন"""
    print("🔍 ZombieCoder Model Detector")
    print("=" * 50)
    
    detector = ModelDetector()
    
    # Detect models
    print("🔍 Detecting models...")
    models = detector.detect_all_models()
    
    if not models:
        print("❌ No models found")
        return
    
    # Display detected models
    print(f"\n✅ Found {len(models)} models:")
    for model in models:
        print(f"  - {model['name']} ({model['type']}) - {model['provider']}")
    
    # Save to JSON
    detector.save_to_json()
    
    # Send to server
    print("\n📡 Sending to server...")
    if detector.send_to_server():
        print("✅ Models registered with server")
    else:
        print("❌ Failed to register with server")
    
    print("\n🎉 Model detection completed!")

if __name__ == "__main__":
    main()
