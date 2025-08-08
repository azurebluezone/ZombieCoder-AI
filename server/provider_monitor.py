#!/usr/bin/env python3
"""
Provider Monitor System
Real-time monitoring and health checking for AI providers
"""

import asyncio
import json
import logging
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import threading
import queue
import requests
from concurrent.futures import ThreadPoolExecutor

from provider_manager import get_provider_router

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class HealthCheck:
    """Provider health check result"""
    provider_name: str
    timestamp: datetime
    status: str  # healthy, unhealthy, error
    response_time: float
    error_message: Optional[str] = None
    success: bool = False

@dataclass
class PerformanceMetrics:
    """Provider performance metrics"""
    provider_name: str
    avg_response_time: float
    success_rate: float
    error_rate: float
    total_requests: int
    successful_requests: int
    failed_requests: int
    uptime_percentage: float
    last_24h_requests: int
    last_24h_errors: int

class ProviderMonitor:
    """Real-time provider monitoring system"""
    
    def __init__(self):
        self.router = get_provider_router()
        self.health_checks: Dict[str, List[HealthCheck]] = {}
        self.performance_metrics: Dict[str, PerformanceMetrics] = {}
        self.monitoring_active = False
        self.monitor_thread = None
        self.health_check_interval = 30  # seconds
        self.max_health_history = 100
        
        # Performance tracking
        self.request_history: Dict[str, List[Dict]] = {}
        self.error_history: Dict[str, List[Dict]] = {}
        
    def start_monitoring(self):
        """Start the monitoring system"""
        if not self.monitoring_active:
            self.monitoring_active = True
            self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
            self.monitor_thread.start()
            logger.info("✅ Provider monitoring started")
    
    def stop_monitoring(self):
        """Stop the monitoring system"""
        self.monitoring_active = False
        if self.monitor_thread:
            self.monitor_thread.join()
        logger.info("🛑 Provider monitoring stopped")
    
    def _monitor_loop(self):
        """Main monitoring loop"""
        while self.monitoring_active:
            try:
                self._perform_health_checks()
                self._update_performance_metrics()
                time.sleep(self.health_check_interval)
            except Exception as e:
                logger.error(f"❌ Error in monitoring loop: {e}")
                time.sleep(5)  # Wait before retrying
    
    def _perform_health_checks(self):
        """Perform health checks on all active providers"""
        active_providers = self.router.active_providers
        
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            for provider_name in active_providers:
                future = executor.submit(self._check_provider_health, provider_name)
                futures.append(future)
            
            # Wait for all health checks to complete
            for future in futures:
                try:
                    future.result(timeout=10)
                except Exception as e:
                    logger.error(f"❌ Health check error: {e}")
    
    def _check_provider_health(self, provider_name: str):
        """Check health of a specific provider"""
        start_time = time.time()
        health_check = HealthCheck(
            provider_name=provider_name,
            timestamp=datetime.now(),
            status='error',
            response_time=0,
            success=False
        )
        
        try:
            provider = self.router.providers.get(provider_name)
            if not provider:
                health_check.error_message = "Provider not found"
                self._add_health_check(health_check)
                return
            
            # Test provider based on type
            if provider.type == 'local':
                success = self._test_local_provider(provider)
            elif provider.type == 'cloud':
                success = self._test_cloud_provider(provider)
            elif provider.type == 'fallback':
                success = self._test_fallback_provider(provider)
            else:
                success = self._test_generic_provider(provider)
            
            response_time = time.time() - start_time
            
            health_check.response_time = response_time
            health_check.success = success
            health_check.status = 'healthy' if success else 'unhealthy'
            
            if not success:
                health_check.error_message = "Health check failed"
            
        except Exception as e:
            health_check.error_message = str(e)
            health_check.response_time = time.time() - start_time
        
        self._add_health_check(health_check)
    
    def _test_local_provider(self, provider) -> bool:
        """Test local provider health"""
        try:
            # For local providers, check if the service is running
            if provider.name == 'ollama':
                response = requests.get('http://localhost:11434/api/tags', timeout=5)
                return response.status_code == 200
            elif provider.name == 'local':
                # Check if local model is available
                return True  # Assume local is always available
            else:
                return True
        except:
            return False
    
    def _test_cloud_provider(self, provider) -> bool:
        """Test cloud provider health"""
        try:
            # For cloud providers, check API endpoint
            if provider.base_url:
                response = requests.get(f"{provider.base_url}/health", timeout=10)
                return response.status_code == 200
            else:
                return True  # Assume healthy if no endpoint
        except:
            return False
    
    def _test_fallback_provider(self, provider) -> bool:
        """Test fallback provider health"""
        try:
            # Fallback providers are usually always available
            return True
        except:
            return False
    
    def _test_generic_provider(self, provider) -> bool:
        """Test generic provider health"""
        try:
            # Generic health check
            return True
        except:
            return False
    
    def _add_health_check(self, health_check: HealthCheck):
        """Add health check to history"""
        if health_check.provider_name not in self.health_checks:
            self.health_checks[health_check.provider_name] = []
        
        self.health_checks[health_check.provider_name].append(health_check)
        
        # Maintain history size
        if len(self.health_checks[health_check.provider_name]) > self.max_health_history:
            self.health_checks[health_check.provider_name].pop(0)
    
    def _update_performance_metrics(self):
        """Update performance metrics for all providers"""
        for provider_name in self.router.providers.keys():
            self._calculate_provider_metrics(provider_name)
    
    def _calculate_provider_metrics(self, provider_name: str):
        """Calculate performance metrics for a provider"""
        health_checks = self.health_checks.get(provider_name, [])
        memory = self.router.get_provider_memory(provider_name)
        
        if not health_checks:
            return
        
        # Calculate metrics from health checks
        recent_checks = [h for h in health_checks if h.timestamp > datetime.now() - timedelta(hours=24)]
        
        if not recent_checks:
            return
        
        total_checks = len(recent_checks)
        successful_checks = len([h for h in recent_checks if h.success])
        avg_response_time = sum(h.response_time for h in recent_checks) / total_checks
        success_rate = successful_checks / total_checks if total_checks > 0 else 0
        error_rate = 1 - success_rate
        
        # Get memory stats
        total_requests = memory.usage_stats['total_requests'] if memory else 0
        successful_requests = memory.success_count if memory else 0
        failed_requests = memory.error_count if memory else 0
        
        # Calculate uptime percentage
        healthy_checks = len([h for h in recent_checks if h.status == 'healthy'])
        uptime_percentage = (healthy_checks / total_checks * 100) if total_checks > 0 else 0
        
        # Last 24h metrics
        last_24h_checks = [h for h in health_checks if h.timestamp > datetime.now() - timedelta(hours=1)]
        last_24h_requests = len(last_24h_checks)
        last_24h_errors = len([h for h in last_24h_checks if not h.success])
        
        metrics = PerformanceMetrics(
            provider_name=provider_name,
            avg_response_time=avg_response_time,
            success_rate=success_rate,
            error_rate=error_rate,
            total_requests=total_requests,
            successful_requests=successful_requests,
            failed_requests=failed_requests,
            uptime_percentage=uptime_percentage,
            last_24h_requests=last_24h_requests,
            last_24h_errors=last_24h_errors
        )
        
        self.performance_metrics[provider_name] = metrics
    
    def get_provider_health(self, provider_name: str) -> Dict:
        """Get health status for a specific provider"""
        health_checks = self.health_checks.get(provider_name, [])
        metrics = self.performance_metrics.get(provider_name)
        
        if not health_checks:
            return {
                'provider_name': provider_name,
                'status': 'unknown',
                'last_check': None,
                'response_time': 0,
                'uptime_percentage': 0,
                'recent_checks': []
            }
        
        latest_check = health_checks[-1] if health_checks else None
        
        return {
            'provider_name': provider_name,
            'status': latest_check.status if latest_check else 'unknown',
            'last_check': latest_check.timestamp.isoformat() if latest_check else None,
            'response_time': latest_check.response_time if latest_check else 0,
            'uptime_percentage': metrics.uptime_percentage if metrics else 0,
            'recent_checks': [
                {
                    'timestamp': h.timestamp.isoformat(),
                    'status': h.status,
                    'response_time': h.response_time,
                    'success': h.success,
                    'error_message': h.error_message
                }
                for h in health_checks[-10:]  # Last 10 checks
            ]
        }
    
    def get_all_providers_health(self) -> Dict:
        """Get health status for all providers"""
        health_status = {}
        
        for provider_name in self.router.providers.keys():
            health_status[provider_name] = self.get_provider_health(provider_name)
        
        return {
            'total_providers': len(self.router.providers),
            'active_providers': len(self.router.active_providers),
            'providers': health_status
        }
    
    def get_performance_metrics(self, provider_name: str) -> Optional[PerformanceMetrics]:
        """Get performance metrics for a specific provider"""
        return self.performance_metrics.get(provider_name)
    
    def get_all_performance_metrics(self) -> Dict:
        """Get performance metrics for all providers"""
        return {
            'providers': self.performance_metrics,
            'summary': {
                'total_providers': len(self.router.providers),
                'active_providers': len(self.router.active_providers),
                'average_uptime': sum(m.uptime_percentage for m in self.performance_metrics.values()) / len(self.performance_metrics) if self.performance_metrics else 0,
                'total_requests_24h': sum(m.last_24h_requests for m in self.performance_metrics.values()),
                'total_errors_24h': sum(m.last_24h_errors for m in self.performance_metrics.values())
            }
        }
    
    def record_request(self, provider_name: str, success: bool, response_time: float):
        """Record a request for performance tracking"""
        timestamp = datetime.now()
        
        if provider_name not in self.request_history:
            self.request_history[provider_name] = []
        
        self.request_history[provider_name].append({
            'timestamp': timestamp,
            'success': success,
            'response_time': response_time
        })
        
        # Maintain history size
        if len(self.request_history[provider_name]) > 1000:
            self.request_history[provider_name].pop(0)
        
        if not success:
            if provider_name not in self.error_history:
                self.error_history[provider_name] = []
            
            self.error_history[provider_name].append({
                'timestamp': timestamp,
                'response_time': response_time
            })
            
            # Maintain error history size
            if len(self.error_history[provider_name]) > 100:
                self.error_history[provider_name].pop(0)

# Global monitor instance
provider_monitor = ProviderMonitor()

def get_provider_monitor() -> ProviderMonitor:
    """Get the global provider monitor instance"""
    return provider_monitor

def start_provider_monitoring():
    """Start provider monitoring"""
    monitor = get_provider_monitor()
    monitor.start_monitoring()

def stop_provider_monitoring():
    """Stop provider monitoring"""
    monitor = get_provider_monitor()
    monitor.stop_monitoring()
