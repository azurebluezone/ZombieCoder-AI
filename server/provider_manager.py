import json
import logging
import time
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import threading
import queue

from database_config import db_config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ProviderMemory:
    """Individual provider memory structure"""
    provider_id: int
    provider_name: str
    conversation_history: List[Dict]
    context_window: List[Dict]
    usage_stats: Dict
    last_used: datetime
    error_count: int
    success_count: int
    total_tokens: int
    memory_size: int = 1000  # Max memory entries
    
    def add_conversation(self, message: Dict):
        """Add conversation to memory"""
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'message': message,
            'tokens': message.get('tokens', 0)
        })
        
        # Maintain memory size
        if len(self.conversation_history) > self.memory_size:
            self.conversation_history.pop(0)
    
    def add_context(self, context: Dict):
        """Add context to memory"""
        self.context_window.append({
            'timestamp': datetime.now().isoformat(),
            'context': context
        })
        
        # Maintain context window size
        if len(self.context_window) > 100:
            self.context_window.pop(0)
    
    def update_stats(self, success: bool, tokens: int = 0):
        """Update provider statistics"""
        if success:
            self.success_count += 1
        else:
            self.error_count += 1
        
        self.total_tokens += tokens
        self.last_used = datetime.now()

@dataclass
class ProviderConfig:
    """Provider configuration from database"""
    id: int
    name: str
    display_name: str
    type: str  # local, cloud, fallback, paid
    category: str  # llm, image, speech, etc.
    api_key: str
    base_url: str
    model_name: str
    config: Dict
    status: str  # active, inactive, error, maintenance
    priority: int
    is_free: bool
    is_auto_detect: bool
    rate_limit_per_minute: int
    rate_limit_per_hour: int
    fallback_provider_id: Optional[int]

class SmartProviderRouter:
    """Smart routing system for providers"""
    
    def __init__(self):
        self.providers: Dict[str, ProviderConfig] = {}
        self.provider_memories: Dict[str, ProviderMemory] = {}
        self.active_providers: List[str] = []
        self.fallback_chain: List[str] = []
        self.load_lock = threading.Lock()
        self.memory_lock = threading.Lock()
        
        # Load providers from database
        self.load_providers_from_db()
        self.build_fallback_chain()
    
    def load_providers_from_db(self):
        """Load all providers from MySQL database"""
        try:
            conn = db_config.get_mysql_connection('modelsraver')
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, name, display_name, type, category, api_key, base_url, 
                       model_name, config, status, priority, is_free, is_auto_detect,
                       rate_limit_per_minute, rate_limit_per_hour, fallback_provider_id
                FROM providers 
                ORDER BY priority
            """)
            
            providers = cursor.fetchall()
            
            with self.load_lock:
                self.providers.clear()
                self.active_providers.clear()
                
                for provider_data in providers:
                    provider = ProviderConfig(
                        id=provider_data[0],
                        name=provider_data[1],
                        display_name=provider_data[2],
                        type=provider_data[3],
                        category=provider_data[4],
                        api_key=provider_data[5] or '',
                        base_url=provider_data[6] or '',
                        model_name=provider_data[7] or '',
                        config=json.loads(provider_data[8]) if provider_data[8] else {},
                        status=provider_data[9],
                        priority=provider_data[10],
                        is_free=bool(provider_data[11]),
                        is_auto_detect=bool(provider_data[12]),
                        rate_limit_per_minute=provider_data[13] or 0,
                        rate_limit_per_hour=provider_data[14] or 0,
                        fallback_provider_id=provider_data[15]
                    )
                    
                    self.providers[provider.name] = provider
                    
                    # Initialize memory for active providers
                    if provider.status == 'active':
                        self.active_providers.append(provider.name)
                        self.initialize_provider_memory(provider.name)
            
            conn.close()
            logger.info(f"✅ Loaded {len(self.providers)} providers from database")
            logger.info(f"✅ Active providers: {self.active_providers}")
            
        except Exception as e:
            logger.error(f"❌ Error loading providers: {e}")
    
    def initialize_provider_memory(self, provider_name: str):
        """Initialize memory for a provider"""
        if provider_name not in self.provider_memories:
            provider = self.providers[provider_name]
            memory = ProviderMemory(
                provider_id=provider.id,
                provider_name=provider_name,
                conversation_history=[],
                context_window=[],
                usage_stats={
                    'requests_per_minute': 0,
                    'requests_per_hour': 0,
                    'total_requests': 0,
                    'successful_requests': 0,
                    'failed_requests': 0,
                    'average_response_time': 0
                },
                last_used=datetime.now(),
                error_count=0,
                success_count=0,
                total_tokens=0
            )
            
            with self.memory_lock:
                self.provider_memories[provider_name] = memory
            
            logger.info(f"✅ Initialized memory for provider: {provider_name}")
    
    def build_fallback_chain(self):
        """Build fallback chain based on provider priorities and types"""
        self.fallback_chain = []
        
        # First: Free providers
        free_providers = [p for p in self.active_providers 
                         if self.providers[p].is_free and self.providers[p].status == 'active']
        
        # Second: Paid providers
        paid_providers = [p for p in self.active_providers 
                         if not self.providers[p].is_free and self.providers[p].status == 'active']
        
        # Third: Fallback providers
        fallback_providers = [p for p in self.active_providers 
                             if self.providers[p].type == 'fallback' and self.providers[p].status == 'active']
        
        self.fallback_chain = free_providers + paid_providers + fallback_providers
        logger.info(f"✅ Built fallback chain: {self.fallback_chain}")
    
    def get_best_provider(self, category: str = 'llm', prefer_free: bool = True) -> Optional[str]:
        """Get the best available provider for a category"""
        available_providers = []
        
        for provider_name in self.fallback_chain:
            provider = self.providers[provider_name]
            
            # Check category match
            if provider.category != category:
                continue
            
            # Check rate limits
            memory = self.provider_memories.get(provider_name)
            if memory:
                current_time = datetime.now()
                time_diff = (current_time - memory.last_used).total_seconds()
                
                # Reset counters if time has passed
                if time_diff > 60:  # Reset per-minute counter
                    memory.usage_stats['requests_per_minute'] = 0
                if time_diff > 3600:  # Reset per-hour counter
                    memory.usage_stats['requests_per_hour'] = 0
                
                # Check rate limits
                if (memory.usage_stats['requests_per_minute'] >= provider.rate_limit_per_minute and 
                    provider.rate_limit_per_minute > 0):
                    continue
                if (memory.usage_stats['requests_per_hour'] >= provider.rate_limit_per_hour and 
                    provider.rate_limit_per_hour > 0):
                    continue
            
            available_providers.append(provider_name)
        
        if not available_providers:
            return None
        
        # Prefer free providers if requested
        if prefer_free:
            free_providers = [p for p in available_providers if self.providers[p].is_free]
            if free_providers:
                return free_providers[0]
        
        # Return first available (highest priority)
        return available_providers[0]
    
    def route_request(self, request_data: Dict, category: str = 'llm', prefer_free: bool = True) -> Dict:
        """Route request to best available provider"""
        provider_name = self.get_best_provider(category, prefer_free)
        
        if not provider_name:
            return {
                'success': False,
                'error': 'No available providers for this request',
                'provider': None
            }
        
        provider = self.providers[provider_name]
        memory = self.provider_memories.get(provider_name)
        
        # Update usage stats
        if memory:
            memory.usage_stats['requests_per_minute'] += 1
            memory.usage_stats['requests_per_hour'] += 1
            memory.usage_stats['total_requests'] += 1
            memory.last_used = datetime.now()
        
        # Add to memory
        if memory:
            memory.add_conversation(request_data)
        
        return {
            'success': True,
            'provider': provider_name,
            'provider_config': asdict(provider),
            'memory': asdict(memory) if memory else None
        }
    
    def update_provider_status(self, provider_name: str, status: str):
        """Update provider status in database and memory"""
        try:
            conn = db_config.get_mysql_connection('modelsraver')
            cursor = conn.cursor()
            
            cursor.execute("""
                UPDATE providers 
                SET status = %s, updated_at = NOW() 
                WHERE name = %s
            """, (status, provider_name))
            
            conn.commit()
            conn.close()
            
            # Update local state
            if provider_name in self.providers:
                self.providers[provider_name].status = status
                
                if status == 'active' and provider_name not in self.active_providers:
                    self.active_providers.append(provider_name)
                    self.initialize_provider_memory(provider_name)
                elif status != 'active' and provider_name in self.active_providers:
                    self.active_providers.remove(provider_name)
            
            self.build_fallback_chain()
            logger.info(f"✅ Updated provider {provider_name} status to {status}")
            
        except Exception as e:
            logger.error(f"❌ Error updating provider status: {e}")
    
    def get_provider_memory(self, provider_name: str) -> Optional[ProviderMemory]:
        """Get memory for a specific provider"""
        return self.provider_memories.get(provider_name)
    
    def get_all_providers_status(self) -> Dict:
        """Get status of all providers"""
        status = {
            'total_providers': len(self.providers),
            'active_providers': len(self.active_providers),
            'providers': {}
        }
        
        for name, provider in self.providers.items():
            memory = self.provider_memories.get(name)
            status['providers'][name] = {
                'config': asdict(provider),
                'memory': asdict(memory) if memory else None,
                'is_active': name in self.active_providers
            }
        
        return status
    
    def refresh_providers(self):
        """Refresh providers from database"""
        self.load_providers_from_db()
        self.build_fallback_chain()
        logger.info("✅ Refreshed providers from database")

# Global router instance
provider_router = SmartProviderRouter()

def get_provider_router() -> SmartProviderRouter:
    """Get the global provider router instance"""
    return provider_router

def update_provider_status():
    """Update provider status - disable paid, enable free"""
    try:
        conn = db_config.get_mysql_connection('modelsraver')
        cursor = conn.cursor()
        
        # Disable paid providers
        cursor.execute("""
            UPDATE providers 
            SET status = 'inactive', is_active = 0 
            WHERE is_free = 0 OR api_key IS NOT NULL
        """)
        
        # Enable free providers
        cursor.execute("""
            UPDATE providers 
            SET status = 'active', is_active = 1 
            WHERE is_free = 1 AND (api_key IS NULL OR api_key = '')
        """)
        
        conn.commit()
        conn.close()
        
        print("✅ Provider status updated successfully")
        print("  🚫 Paid providers: Disabled")
        print("  ✅ Free providers: Enabled")
        
    except Exception as e:
        print(f"❌ Error updating provider status: {e}")
