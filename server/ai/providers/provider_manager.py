#!/usr/bin/env python3
"""
ZombieCoder AI Provider Manager
Manages multiple AI providers with intelligent fallback mechanisms
"""

import yaml
import requests
import time
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import os

logger = logging.getLogger(__name__)

class ProviderManager:
    """Manages AI providers with fallback mechanisms"""
    
    def __init__(self, config_path: str = None):
        self.config_path = config_path or "server/ai/config/providers.yaml"
        self.providers = {}
        self.agent_preferences = {}
        self.fallback_strategies = {}
        self.circuit_breakers = {}
        self.usage_stats = {}
        
        self.load_config()
        self.initialize_providers()
    
    def load_config(self):
        """Load provider configuration from YAML file"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            
            self.providers = config.get('providers', {})
            self.agent_preferences = config.get('agents', {})
            self.fallback_strategies = config.get('fallback_strategies', {})
            
            logger.info(f"✅ Loaded {len(self.providers)} providers from config")
            
        except Exception as e:
            logger.error(f"❌ Failed to load provider config: {e}")
            # Use default configuration
            self.setup_default_config()
    
    def setup_default_config(self):
        """Setup default provider configuration"""
        self.providers = {
            'openai': {
                'name': 'OpenAI',
                'type': 'cloud',
                'priority': 1,
                'enabled': True,
                'config': {
                    'api_url': 'https://api.openai.com/v1',
                    'models': ['gpt-3.5-turbo', 'gpt-4'],
                    'max_tokens': 4000,
                    'temperature': 0.7
                },
                'fallback_to': ['anthropic', 'local', 'groq']
            },
            'anthropic': {
                'name': 'Anthropic',
                'type': 'cloud',
                'priority': 2,
                'enabled': True,
                'config': {
                    'api_url': 'https://api.anthropic.com',
                    'models': ['claude-3-sonnet', 'claude-3-opus'],
                    'max_tokens': 4000,
                    'temperature': 0.7
                },
                'fallback_to': ['openai', 'local', 'groq']
            },
            'local': {
                'name': 'Local Models',
                'type': 'local',
                'priority': 3,
                'enabled': True,
                'config': {
                    'api_url': 'http://localhost:11434',
                    'models': ['llama2', 'mistral', 'codellama'],
                    'max_tokens': 2000,
                    'temperature': 0.7
                },
                'fallback_to': ['openai', 'anthropic', 'groq']
            },
            'groq': {
                'name': 'Groq',
                'type': 'cloud',
                'priority': 4,
                'enabled': True,
                'config': {
                    'api_url': 'https://api.groq.com',
                    'models': ['llama2-70b-4096', 'mixtral-8x7b-32768'],
                    'max_tokens': 4000,
                    'temperature': 0.7
                },
                'fallback_to': ['openai', 'anthropic', 'local']
            }
        }
        
        # Default agent preferences
        for agent in ['assistant', 'coder', 'reviewer', 'explainer', 'fixer', 
                     'creative', 'business', 'learning', 'security', 'translator']:
            self.agent_preferences[agent] = {
                'preferred_providers': ['openai', 'anthropic', 'local', 'groq'],
                'fallback_strategy': 'round_robin'
            }
    
    def initialize_providers(self):
        """Initialize provider connections and test availability"""
        for provider_id, provider_config in self.providers.items():
            if provider_config.get('enabled', True):
                self.test_provider(provider_id, provider_config)
    
    def test_provider(self, provider_id: str, provider_config: Dict) -> bool:
        """Test if a provider is available"""
        try:
            # Test local provider
            if provider_config['type'] == 'local':
                response = requests.get(f"{provider_config['config']['api_url']}/api/tags", 
                                     timeout=5)
                if response.status_code == 200:
                    logger.info(f"✅ {provider_config['name']} (local) is available")
                    return True
                else:
                    logger.warning(f"⚠️ {provider_config['name']} (local) is not responding")
                    return False
            
            # For cloud providers, we'll assume they're available
            # In production, you'd want to test API keys and connectivity
            logger.info(f"✅ {provider_config['name']} (cloud) is configured")
            return True
            
        except Exception as e:
            logger.warning(f"⚠️ {provider_config['name']} test failed: {e}")
            return False
    
    def get_provider_for_agent(self, agent_id: str, task_type: str = None) -> str:
        """Get the best provider for a specific agent and task"""
        agent_config = self.agent_preferences.get(agent_id, {})
        preferred_providers = agent_config.get('preferred_providers', 
                                            ['openai', 'anthropic', 'local', 'groq'])
        
        # Try preferred providers in order
        for provider_id in preferred_providers:
            if self.is_provider_available(provider_id):
                return provider_id
        
        # If no preferred providers available, try any available provider
        for provider_id, provider_config in self.providers.items():
            if provider_config.get('enabled', True) and self.is_provider_available(provider_id):
                return provider_id
        
        # Fallback to local if nothing else works
        return 'local'
    
    def is_provider_available(self, provider_id: str) -> bool:
        """Check if a provider is available and not in circuit breaker"""
        if provider_id not in self.providers:
            return False
        
        provider_config = self.providers[provider_id]
        if not provider_config.get('enabled', True):
            return False
        
        # Check circuit breaker
        if provider_id in self.circuit_breakers:
            breaker = self.circuit_breakers[provider_id]
            if breaker['failures'] >= breaker['threshold']:
                if time.time() - breaker['last_failure'] < breaker['recovery_timeout']:
                    return False
                else:
                    # Reset circuit breaker
                    self.circuit_breakers[provider_id] = {
                        'failures': 0,
                        'threshold': 5,
                        'last_failure': 0,
                        'recovery_timeout': 60
                    }
        
        return True
    
    def process_request(self, agent_id: str, prompt: str, task_type: str = None) -> Dict[str, Any]:
        """Process a request using the best available provider with fallback"""
        start_time = time.time()
        
        # Get primary provider
        primary_provider = self.get_provider_for_agent(agent_id, task_type)
        
        # Try primary provider
        result = self.try_provider(primary_provider, prompt, agent_id)
        if result['success']:
            return result
        
        # If primary fails, try fallback providers
        provider_config = self.providers[primary_provider]
        fallback_providers = provider_config.get('fallback_to', [])
        
        for fallback_provider in fallback_providers:
            if self.is_provider_available(fallback_provider):
                logger.info(f"🔄 Trying fallback provider: {fallback_provider}")
                result = self.try_provider(fallback_provider, prompt, agent_id)
                if result['success']:
                    return result
        
        # If all providers fail, return error response
        return {
            'success': False,
            'error': 'All providers failed',
            'provider': 'none',
            'agent': agent_id,
            'latency_ms': round((time.time() - start_time) * 1000, 2)
        }
    
    def try_provider(self, provider_id: str, prompt: str, agent_id: str) -> Dict[str, Any]:
        """Try to process a request with a specific provider"""
        start_time = time.time()
        
        try:
            provider_config = self.providers[provider_id]
            
            # Simulate provider response (in production, you'd make actual API calls)
            if provider_config['type'] == 'local':
                response = self.call_local_provider(provider_id, prompt, provider_config)
            else:
                response = self.call_cloud_provider(provider_id, prompt, provider_config)
            
            # Update usage stats
            self.update_usage_stats(provider_id, True, time.time() - start_time)
            
            return {
                'success': True,
                'response': response,
                'provider': provider_id,
                'agent': agent_id,
                'latency_ms': round((time.time() - start_time) * 1000, 2),
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            # Update failure stats and circuit breaker
            self.update_usage_stats(provider_id, False, time.time() - start_time)
            self.record_failure(provider_id)
            
            logger.error(f"❌ Provider {provider_id} failed: {e}")
            
            return {
                'success': False,
                'error': str(e),
                'provider': provider_id,
                'agent': agent_id,
                'latency_ms': round((time.time() - start_time) * 1000, 2)
            }
    
    def call_local_provider(self, provider_id: str, prompt: str, config: Dict) -> str:
        """Call a local provider (e.g., Ollama)"""
        try:
            # For Ollama
            response = requests.post(
                f"{config['config']['api_url']}/api/generate",
                json={
                    'model': config['config']['models'][0],
                    'prompt': prompt,
                    'stream': False
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get('response', 'No response from local provider')
            else:
                raise Exception(f"Local provider returned status {response.status_code}")
                
        except Exception as e:
            raise Exception(f"Local provider error: {e}")
    
    def call_cloud_provider(self, provider_id: str, prompt: str, config: Dict) -> str:
        """Call a cloud provider (simulated)"""
        # In production, you'd make actual API calls to OpenAI, Anthropic, etc.
        # For now, we'll simulate responses
        
        if provider_id == 'openai':
            return f"OpenAI response to: {prompt[:100]}..."
        elif provider_id == 'anthropic':
            return f"Anthropic response to: {prompt[:100]}..."
        elif provider_id == 'groq':
            return f"Groq response to: {prompt[:100]}..."
        else:
            return f"Cloud provider response to: {prompt[:100]}..."
    
    def update_usage_stats(self, provider_id: str, success: bool, latency: float):
        """Update usage statistics for a provider"""
        if provider_id not in self.usage_stats:
            self.usage_stats[provider_id] = {
                'total_requests': 0,
                'successful_requests': 0,
                'failed_requests': 0,
                'total_latency': 0,
                'average_latency': 0
            }
        
        stats = self.usage_stats[provider_id]
        stats['total_requests'] += 1
        stats['total_latency'] += latency
        
        if success:
            stats['successful_requests'] += 1
        else:
            stats['failed_requests'] += 1
        
        stats['average_latency'] = stats['total_latency'] / stats['total_requests']
    
    def record_failure(self, provider_id: str):
        """Record a provider failure for circuit breaker"""
        if provider_id not in self.circuit_breakers:
            self.circuit_breakers[provider_id] = {
                'failures': 0,
                'threshold': 5,
                'last_failure': 0,
                'recovery_timeout': 60
            }
        
        breaker = self.circuit_breakers[provider_id]
        breaker['failures'] += 1
        breaker['last_failure'] = time.time()
    
    def get_provider_status(self) -> Dict[str, Any]:
        """Get status of all providers"""
        status = {
            'providers': {},
            'usage_stats': self.usage_stats,
            'circuit_breakers': self.circuit_breakers
        }
        
        for provider_id, provider_config in self.providers.items():
            status['providers'][provider_id] = {
                'name': provider_config['name'],
                'type': provider_config['type'],
                'enabled': provider_config.get('enabled', True),
                'available': self.is_provider_available(provider_id),
                'priority': provider_config.get('priority', 999)
            }
        
        return status

# Global provider manager instance
provider_manager = ProviderManager() 