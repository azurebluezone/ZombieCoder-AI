#!/usr/bin/env python3
"""
Fallback Engine - Handles AI provider failures and switching
"""

import time
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import json

class FallbackEngine:
    def __init__(self):
        self.providers = {
            'openai': {
                'name': 'OpenAI',
                'status': 'active',
                'priority': 1,
                'api_key': None,
                'endpoint': 'https://api.openai.com/v1/chat/completions',
                'models': ['gpt-3.5-turbo', 'gpt-4'],
                'fallback_to': ['anthropic', 'local']
            },
            'anthropic': {
                'name': 'Anthropic',
                'status': 'active',
                'priority': 2,
                'api_key': None,
                'endpoint': 'https://api.anthropic.com/v1/messages',
                'models': ['claude-3-sonnet', 'claude-3-haiku'],
                'fallback_to': ['local', 'openai']
            },
            'local': {
                'name': 'Local AI',
                'status': 'active',
                'priority': 3,
                'api_key': None,
                'endpoint': 'http://localhost:11434/api/chat',
                'models': ['llama2', 'mistral', 'codellama'],
                'fallback_to': ['openai', 'anthropic']
            },
            'groq': {
                'name': 'Groq',
                'status': 'active',
                'priority': 4,
                'api_key': None,
                'endpoint': 'https://api.groq.com/openai/v1/chat/completions',
                'models': ['llama3-8b-8192', 'mixtral-8x7b-32768'],
                'fallback_to': ['local', 'openai']
            }
        }
        
        self.current_provider = 'openai'
        self.fallback_history = []
        self.retry_count = 0
        self.max_retries = 3
        
        # Setup logging
        self.logger = logging.getLogger(__name__)
        
    def check_provider_health(self, provider_name: str) -> bool:
        """Check if a provider is healthy and available"""
        try:
            provider = self.providers.get(provider_name)
            if not provider:
                return False
                
            # Check if provider is marked as active
            if provider['status'] != 'active':
                return False
                
            # Check if API key is available
            if not provider['api_key']:
                self.logger.warning(f"Provider {provider_name} has no API key")
                return False
                
            # Here you would add actual health check logic
            # For now, we'll assume all active providers are healthy
            return True
            
        except Exception as e:
            self.logger.error(f"Error checking provider health: {e}")
            return False
    
    def get_next_provider(self, current_provider: str) -> Optional[str]:
        """Get the next available provider in fallback chain"""
        try:
            current = self.providers.get(current_provider)
            if not current:
                return None
                
            fallback_chain = current.get('fallback_to', [])
            
            for provider_name in fallback_chain:
                if self.check_provider_health(provider_name):
                    return provider_name
                    
            return None
            
        except Exception as e:
            self.logger.error(f"Error getting next provider: {e}")
            return None
    
    def switch_provider(self, from_provider: str, to_provider: str, reason: str = "Fallback"):
        """Switch from one provider to another"""
        try:
            self.logger.info(f"Switching from {from_provider} to {to_provider} - Reason: {reason}")
            
            # Update current provider
            self.current_provider = to_provider
            
            # Log the switch
            switch_log = {
                'timestamp': datetime.now().isoformat(),
                'from_provider': from_provider,
                'to_provider': to_provider,
                'reason': reason,
                'retry_count': self.retry_count
            }
            
            self.fallback_history.append(switch_log)
            
            # Reset retry count for new provider
            self.retry_count = 0
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error switching provider: {e}")
            return False
    
    def handle_provider_failure(self, failed_provider: str, error_message: str) -> Optional[str]:
        """Handle provider failure and return next available provider"""
        try:
            self.logger.warning(f"Provider {failed_provider} failed: {error_message}")
            
            # Increment retry count
            self.retry_count += 1
            
            # Check if we should retry the same provider
            if self.retry_count <= self.max_retries:
                self.logger.info(f"Retrying {failed_provider} (attempt {self.retry_count}/{self.max_retries})")
                return failed_provider
            
            # Get next available provider
            next_provider = self.get_next_provider(failed_provider)
            
            if next_provider:
                self.switch_provider(failed_provider, next_provider, f"Max retries exceeded: {error_message}")
                return next_provider
            else:
                self.logger.error("No available fallback providers")
                return None
                
        except Exception as e:
            self.logger.error(f"Error handling provider failure: {e}")
            return None
    
    def get_current_provider_info(self) -> Dict[str, Any]:
        """Get information about the current provider"""
        try:
            provider = self.providers.get(self.current_provider, {})
            
            return {
                'name': self.current_provider,
                'display_name': provider.get('name', 'Unknown'),
                'status': provider.get('status', 'unknown'),
                'priority': provider.get('priority', 0),
                'models': provider.get('models', []),
                'retry_count': self.retry_count,
                'fallback_history': self.fallback_history[-5:]  # Last 5 switches
            }
            
        except Exception as e:
            self.logger.error(f"Error getting provider info: {e}")
            return {}
    
    def reset_fallback_state(self):
        """Reset fallback state to initial conditions"""
        try:
            self.current_provider = 'openai'
            self.retry_count = 0
            self.fallback_history = []
            self.logger.info("Fallback state reset")
            
        except Exception as e:
            self.logger.error(f"Error resetting fallback state: {e}")
    
    def get_fallback_status(self) -> Dict[str, Any]:
        """Get comprehensive fallback system status"""
        try:
            provider_status = {}
            
            for name, provider in self.providers.items():
                provider_status[name] = {
                    'name': provider['name'],
                    'status': provider['status'],
                    'priority': provider['priority'],
                    'healthy': self.check_provider_health(name),
                    'models': provider['models']
                }
            
            return {
                'current_provider': self.current_provider,
                'retry_count': self.retry_count,
                'max_retries': self.max_retries,
                'providers': provider_status,
                'fallback_history': self.fallback_history,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error getting fallback status: {e}")
            return {}

# Global fallback engine instance
fallback_engine = FallbackEngine() 