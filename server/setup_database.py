#!/usr/bin/env python3
"""
ZombieCoder AI - Database Setup Script for Windows
"""

import sqlite3
import os
import json
from datetime import datetime

def create_database():
    """Create and initialize the database"""
    
    # Ensure database directory exists
    os.makedirs('database', exist_ok=True)
    
    # Database file path
    db_path = 'database/zombiecoder_ai.db'
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE,
            password_hash TEXT,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            type TEXT NOT NULL,
            config JSON,
            is_active BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            agent_id INTEGER,
            title TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (agent_id) REFERENCES agents (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER,
            sender_type TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS licenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            license_key TEXT UNIQUE NOT NULL,
            user_id INTEGER,
            type TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS system_config (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT UNIQUE NOT NULL,
            value TEXT,
            description TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert default data
    insert_default_data(cursor)
    
    # Commit and close
    conn.commit()
    conn.close()
    
    print(f"✅ Database created successfully: {db_path}")
    return db_path

def insert_default_data(cursor):
    """Insert default data into the database"""
    
    # Default system configuration
    default_config = [
        ('system_name', 'ZombieCoder AI', 'System name'),
        ('version', '1.0.0', 'System version'),
        ('max_conversations', '100', 'Maximum conversations per user'),
        ('voice_enabled', 'true', 'Voice system enabled'),
        ('bengali_voice_enabled', 'true', 'Bengali voice enabled'),
        ('video_generation_enabled', 'true', 'Video generation enabled'),
        ('image_generation_enabled', 'true', 'Image generation enabled'),
        ('ecommerce_enabled', 'true', 'E-commerce system enabled'),
        ('mobile_app_enabled', 'true', 'Mobile app enabled'),
        ('analytics_enabled', 'true', 'Analytics enabled'),
    ]
    
    for key, value, description in default_config:
        cursor.execute('''
            INSERT OR REPLACE INTO system_config (key, value, description)
            VALUES (?, ?, ?)
        ''', (key, value, description))
    
    # Default agents
    default_agents = [
        ('Personal Assistant', 'Your personal AI assistant for daily tasks', 'assistant', 
         json.dumps({'personality': 'helpful', 'language': 'bengali'})),
        ('Code Helper', 'Specialized in programming and code assistance', 'programmer',
         json.dumps({'languages': ['python', 'javascript', 'java'], 'personality': 'technical'})),
        ('Creative Writer', 'Helps with creative writing and content generation', 'writer',
         json.dumps({'genres': ['fiction', 'poetry', 'articles'], 'personality': 'creative'})),
        ('Business Advisor', 'Provides business and financial advice', 'business',
         json.dumps({'expertise': ['marketing', 'finance', 'strategy'], 'personality': 'professional'})),
        ('Health Assistant', 'Provides health and wellness information', 'health',
         json.dumps({'expertise': ['nutrition', 'exercise', 'mental_health'], 'personality': 'caring'})),
    ]
    
    for name, description, agent_type, config in default_agents:
        cursor.execute('''
            INSERT OR REPLACE INTO agents (name, description, type, config)
            VALUES (?, ?, ?, ?)
        ''', (name, description, agent_type, config))
    
    # Default admin user
    cursor.execute('''
        INSERT OR REPLACE INTO users (username, email, password_hash, role)
        VALUES (?, ?, ?, ?)
    ''', ('admin', 'admin@zombiecoder.ai', 'admin123', 'admin'))
    
    print("✅ Default data inserted successfully")

def create_sample_data():
    """Create sample data for testing"""
    
    db_path = 'database/zombiecoder_ai.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Sample conversations
    sample_conversations = [
        (1, 1, 'General Chat'),
        (1, 2, 'Python Programming Help'),
        (1, 3, 'Creative Writing Session'),
    ]
    
    for user_id, agent_id, title in sample_conversations:
        cursor.execute('''
            INSERT INTO conversations (user_id, agent_id, title)
            VALUES (?, ?, ?)
        ''', (user_id, agent_id, title))
    
    # Sample messages
    sample_messages = [
        (1, 'user', 'Hello, how can you help me today?'),
        (1, 'assistant', 'Hello! I\'m your personal AI assistant. I can help you with various tasks like answering questions, writing code, creating content, and much more. What would you like to work on?'),
        (2, 'user', 'I need help with Python programming'),
        (2, 'assistant', 'I\'d be happy to help you with Python programming! I can assist with syntax, debugging, best practices, and more. What specific Python topic or problem would you like to discuss?'),
    ]
    
    for conversation_id, sender_type, content in sample_messages:
        cursor.execute('''
            INSERT INTO messages (conversation_id, sender_type, content)
            VALUES (?, ?, ?)
        ''', (conversation_id, sender_type, content))
    
    conn.commit()
    conn.close()
    
    print("✅ Sample data created successfully")

if __name__ == "__main__":
    print("🚀 Setting up ZombieCoder AI Database...")
    print("=" * 50)
    
    try:
        # Create database
        db_path = create_database()
        
        # Create sample data
        create_sample_data()
        
        print("=" * 50)
        print("🎉 Database setup completed successfully!")
        print(f"📁 Database location: {os.path.abspath(db_path)}")
        print("\n📋 Database includes:")
        print("   • Users table")
        print("   • Agents table")
        print("   • Conversations table")
        print("   • Messages table")
        print("   • Licenses table")
        print("   • System configuration")
        print("   • Default admin user (admin/admin123)")
        print("   • 5 default AI agents")
        print("   • Sample conversations and messages")
        
    except Exception as e:
        print(f"❌ Error setting up database: {e}")
        exit(1) 