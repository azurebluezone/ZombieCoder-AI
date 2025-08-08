#!/usr/bin/env python3
"""
Agent Name Update Script
This script allows you to update the agent name in configuration files.
"""

import json
import yaml
import os
import sys
from pathlib import Path

def load_config(file_path: str) -> dict:
    """Load configuration from JSON or YAML file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            if file_path.endswith('.json'):
                return json.load(f)
            elif file_path.endswith('.yaml') or file_path.endswith('.yml'):
                return yaml.safe_load(f)
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return {}

def save_config(file_path: str, config: dict) -> bool:
    """Save configuration to JSON or YAML file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            if file_path.endswith('.json'):
                json.dump(config, f, ensure_ascii=False, indent=2)
            elif file_path.endswith('.yaml') or file_path.endswith('.yml'):
                yaml.dump(config, f, default_flow_style=False, allow_unicode=True)
        return True
    except Exception as e:
        print(f"Error saving {file_path}: {e}")
        return False

def update_agent_name(new_name: str, display_name: str = None) -> bool:
    """Update agent name in all configuration files"""
    
    # Configuration files to update
    config_files = [
        "server/ai/agents/config/agent_config.json",
        "server/ai/agents/registry.yaml",
        "server/ai/agents/base_agent.py",
        "server/ai/agents/config/master_config.yaml"
    ]
    
    success_count = 0
    
    for file_path in config_files:
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            continue
            
        config = load_config(file_path)
        if not config:
            continue
            
        # Update agent name based on file type
        if file_path.endswith('.json'):
            if 'agent_name' in config:
                config['agent_name'] = new_name
            if 'agent_display_name' in config and display_name:
                config['agent_display_name'] = display_name
                
        elif file_path.endswith('.yaml') or file_path.endswith('.yml'):
            if 'agents' in config:
                for agent in config['agents']:
                    if 'name' in agent and agent['name'] == 'instruct':
                        agent['description'] = f"{new_name} (শিক্ষক)"
                    elif 'name' in agent and agent['name'] == 'girlfriend_gpt':
                        agent['description'] = f"{new_name} (গার্লফ্রেন্ড এজেন্ট)"
                        
        if save_config(file_path, config):
            print(f"✅ Updated: {file_path}")
            success_count += 1
        else:
            print(f"❌ Failed to update: {file_path}")
    
    return success_count > 0

def update_documentation_files(new_name: str) -> bool:
    """Update agent name in documentation files"""
    
    doc_files = [
        "docs/AGENT_RESPONSE_SOURCE_TRACKER.md",
        "docs/AGENT_SELECTION_AND_FALLBACK_GUIDE.md"
    ]
    
    success_count = 0
    
    for file_path in doc_files:
        if not os.path.exists(file_path):
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Replace agent name in documentation
            content = content.replace("Cursor AI Assistant", new_name)
            content = content.replace("Local Agent", "Local Agent")
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            print(f"✅ Updated documentation: {file_path}")
            success_count += 1
            
        except Exception as e:
            print(f"❌ Failed to update documentation {file_path}: {e}")
    
    return success_count > 0

def main():
    """Main function"""
    print("🤖 Agent Name Update Script")
    print("=" * 40)
    
    if len(sys.argv) < 2:
        print("Usage: python update_agent_name.py <new_agent_name> [display_name]")
        print("Example: python update_agent_name.py 'ZombieCoder AI (Local)' 'ZombieCoder AI Assistant'")
        sys.exit(1)
    
    new_name = sys.argv[1]
    display_name = sys.argv[2] if len(sys.argv) > 2 else new_name
    
    print(f"🔄 Updating agent name to: {new_name}")
    print(f"📝 Display name: {display_name}")
    print()
    
    # Update configuration files
    config_success = update_agent_name(new_name, display_name)
    
    # Update documentation files
    doc_success = update_documentation_files(new_name)
    
    print()
    print("=" * 40)
    if config_success and doc_success:
        print("✅ Agent name updated successfully!")
        print(f"🤖 New agent name: {new_name}")
        print(f"📝 Display name: {display_name}")
    else:
        print("⚠️ Some files could not be updated. Please check the errors above.")
    
    print()
    print("🔄 Please restart your server for changes to take effect.")

if __name__ == "__main__":
    main()
