#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ollama Provider for MCP Dispatcher
"""

import requests
import json
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

def process(input_text: str, model: str = "mistral") -> str:
    """Process input using Ollama"""
    try:
        payload = {
            "model": model,
            "prompt": input_text,
            "stream": False
        }
        
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('response', '')
        else:
            logger.error(f"Ollama API error: {response.status_code}")
            return f"Error: Ollama API returned {response.status_code}"
            
    except Exception as e:
        logger.error(f"Error in Ollama provider: {e}")
        return f"Error: {str(e)}"

def run(input_text: str) -> Dict:
    """Run Ollama provider"""
    try:
        result = process(input_text)
        return {
            "success": True,
            "result": result,
            "provider": "ollama",
            "model": "mistral"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "provider": "ollama"
        } 