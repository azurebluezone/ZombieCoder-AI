#!/usr/bin/env python3
"""
Provider Configuration for ZombieCoder Dashboard
Manages API keys and settings for all 23+ providers with Free Tier Priority
"""

import os
from pathlib import Path

# Provider API Keys and Configuration - Free Tier Priority
PROVIDER_CONFIG = {
    # Free Tier Providers (Priority 1-5)
    'groq': {
        'api_key': os.getenv('GROQ_API_KEY', ''),
        'base_url': 'https://api.groq.com/openai/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': 'Free LLaMA models'
    },
    'huggingface': {
        'api_key': os.getenv('HUGGINGFACE_API_KEY', ''),
        'base_url': 'https://api-inference.huggingface.co',
        'models_endpoint': '/models/gpt2',
        'timeout': 5,
        'free_tier': 'Unlimited small models'
    },
    'deepinfra': {
        'api_key': os.getenv('DEEPINFRA_API_KEY', ''),
        'base_url': 'https://api.deepinfra.com/v1/openai',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': '5K tokens/day'
    },
    'together': {
        'api_key': os.getenv('TOGETHER_API_KEY', ''),
        'base_url': 'https://api.together.xyz/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': '100K tokens/month'
    },
    'openrouter': {
        'api_key': os.getenv('OPENROUTER_API_KEY', ''),
        'base_url': 'https://openrouter.ai/api/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': 'Free routes'
    },
    'ai21': {
        'api_key': os.getenv('AI21_API_KEY', ''),
        'base_url': 'https://api.ai21.com/studio/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': '100K tokens/month'
    },
    'mistral': {
        'api_key': os.getenv('MISTRAL_API_KEY', ''),
        'base_url': 'https://api.mistral.ai/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': 'Free tier available'
    },
    'replicate': {
        'api_key': os.getenv('REPLICATE_API_KEY', ''),
        'base_url': 'https://api.replicate.com/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': '$10 free credit'
    },
    'openai': {
        'api_key': os.getenv('OPENAI_API_KEY', ''),
        'base_url': 'https://api.openai.com/v1',
        'models_endpoint': '/models',
        'timeout': 5,
        'free_tier': '$5 credit (3 months)'
    },
    # Additional Providers
    'anthropic': {
        'api_key': os.getenv('ANTHROPIC_API_KEY', ''),
        'base_url': 'https://api.anthropic.com/v1',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'google': {
        'api_key': os.getenv('GOOGLE_API_KEY', ''),
        'base_url': 'https://generativelanguage.googleapis.com/v1beta',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'azure': {
        'api_key': os.getenv('AZURE_OPENAI_API_KEY', ''),
        'base_url': 'https://api.openai.com/v1',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'cohere': {
        'api_key': os.getenv('COHERE_API_KEY', ''),
        'base_url': 'https://api.cohere.ai/v1',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'perplexity': {
        'api_key': os.getenv('PERPLEXITY_API_KEY', ''),
        'base_url': 'https://api.perplexity.ai',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'deepseek': {
        'api_key': os.getenv('DEEPSEEK_API_KEY', ''),
        'base_url': 'https://api.deepseek.com/v1',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'gemini': {
        'api_key': os.getenv('GOOGLE_GEMINI_API_KEY', ''),
        'base_url': 'https://generativelanguage.googleapis.com/v1beta',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'claude': {
        'api_key': os.getenv('CLAUDE_API_KEY', ''),
        'base_url': 'https://api.anthropic.com/v1',
        'models_endpoint': '/models',
        'timeout': 5
    },
    'replit': {
        'api_key': os.getenv('REPLIT_API_KEY', ''),
        'base_url': 'https://api.replit.com/v1',
        'models_endpoint': '/models',
        'timeout': 5
    }
}

# Local Provider Configuration
LOCAL_PROVIDER_CONFIG = {
    'local': {
        'port': None,
        'base_url': 'http://localhost',
        'models_endpoint': '/models',
        'timeout': 2,
        'free_tier': 'Always Free (Offline)'
    },
    'ollama': {
        'port': 11434,
        'base_url': 'http://localhost:11434',
        'models_endpoint': '/api/tags',
        'timeout': 2,
        'free_tier': 'Always Free (Local)'
    },
    'llama': {
        'port': 8080,
        'base_url': 'http://localhost:8080',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'falcon': {
        'port': 8081,
        'base_url': 'http://localhost:8081',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'phi': {
        'port': 8082,
        'base_url': 'http://localhost:8082',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'gemma': {
        'port': 8083,
        'base_url': 'http://localhost:8083',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'qwen': {
        'port': 8084,
        'base_url': 'http://localhost:8084',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'codellama': {
        'port': 8085,
        'base_url': 'http://localhost:8085',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'wizardcoder': {
        'port': 8086,
        'base_url': 'http://localhost:8086',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'starcoder': {
        'port': 8087,
        'base_url': 'http://localhost:8087',
        'models_endpoint': '/v1/models',
        'timeout': 2
    },
    'tabby': {
        'port': 8088,
        'base_url': 'http://localhost:8088',
        'models_endpoint': '/v1/models',
        'timeout': 2
    }
}

def get_provider_config(provider_name):
    """Get configuration for a specific provider"""
    if provider_name in PROVIDER_CONFIG:
        return PROVIDER_CONFIG[provider_name]
    elif provider_name in LOCAL_PROVIDER_CONFIG:
        return LOCAL_PROVIDER_CONFIG[provider_name]
    else:
        return None

def check_api_key(provider_name):
    """Check if API key is configured for a provider"""
    config = get_provider_config(provider_name)
    if config and 'api_key' in config:
        return bool(config['api_key'])
    return True  # Local providers don't need API keys

def get_provider_url(provider_name):
    """Get the full URL for a provider's models endpoint"""
    config = get_provider_config(provider_name)
    if config:
        return f"{config['base_url']}{config['models_endpoint']}"
    return None

def get_provider_timeout(provider_name):
    """Get timeout for a provider"""
    config = get_provider_config(provider_name)
    if config:
        return config.get('timeout', 5)
    return 5

def get_provider_headers(provider_name):
    """Get headers for API requests"""
    config = get_provider_config(provider_name)
    headers = {
        'User-Agent': 'ZombieCoder-Dashboard/1.0',
        'Content-Type': 'application/json'
    }
    
    if config and 'api_key' in config and config['api_key']:
        if provider_name == 'openai' or provider_name == 'azure':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'anthropic' or provider_name == 'claude':
            headers['x-api-key'] = config['api_key']
        elif provider_name == 'huggingface':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'together':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'openrouter':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'groq':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'deepinfra':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'ai21':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'mistral':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'replicate':
            headers['Authorization'] = f"Token {config['api_key']}"
        elif provider_name == 'google' or provider_name == 'gemini':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'cohere':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'perplexity':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'deepseek':
            headers['Authorization'] = f"Bearer {config['api_key']}"
        elif provider_name == 'replit':
            headers['Authorization'] = f"Bearer {config['api_key']}"
    
    return headers

def list_configured_providers():
    """List all providers with their configuration status"""
    configured = []
    unconfigured = []
    
    for provider_name in PROVIDER_CONFIG:
        if check_api_key(provider_name):
            configured.append(provider_name)
        else:
            unconfigured.append(provider_name)
    
    return {
        'configured': configured,
        'unconfigured': unconfigured,
        'local': list(LOCAL_PROVIDER_CONFIG.keys())
    }

def create_env_template():
    """Create a template .env file for API keys"""
    template = """# ZombieCoder Provider API Keys - Free Tier Priority
# Copy this file to .env and add your API keys

# Local
OLLAMA_HOST=http://localhost:11434

# Free Tier Cloud Providers (Priority Order)
GROQ_API_KEY=your-groq-key
HUGGINGFACE_API_KEY=your-hf-key
DEEPINFRA_API_KEY=your-deepinfra-key
TOGETHER_API_KEY=your-together-key
OPENROUTER_API_KEY=your-openrouter-key
AI21_API_KEY=your-ai21-key
MISTRAL_API_KEY=your-mistral-key
REPLICATE_API_KEY=your-replicate-key
OPENAI_API_KEY=your-openai-key

# Additional Providers
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_API_KEY=your-google-key
AZURE_OPENAI_API_KEY=your-azure-key
COHERE_API_KEY=your-cohere-key
PERPLEXITY_API_KEY=your-perplexity-key
DEEPSEEK_API_KEY=your-deepseek-key
GOOGLE_GEMINI_API_KEY=your-gemini-key
CLAUDE_API_KEY=your-claude-key
REPLIT_API_KEY=your-replit-key
"""
    
    with open('.env.template', 'w') as f:
        f.write(template)
    
    return template

if __name__ == '__main__':
    print("🔧 Provider Configuration Status:")
    status = list_configured_providers()
    
    print(f"✅ Configured Providers: {len(status['configured'])}")
    for provider in status['configured']:
        config = get_provider_config(provider)
        free_tier = config.get('free_tier', 'Paid')
        print(f"  - {provider} ({free_tier})")
    
    print(f"❌ Unconfigured Providers: {len(status['unconfigured'])}")
    for provider in status['unconfigured']:
        config = get_provider_config(provider)
        free_tier = config.get('free_tier', 'Paid')
        print(f"  - {provider} ({free_tier})")
    
    print(f"🏠 Local Providers: {len(status['local'])}")
    for provider in status['local']:
        config = get_provider_config(provider)
        free_tier = config.get('free_tier', 'Local')
        print(f"  - {provider} ({free_tier})")
    
    print("\n📝 Creating .env template...")
    create_env_template()
    print("✅ .env.template created successfully!")
