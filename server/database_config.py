import os
import mysql.connector
from mysql.connector import Error
import sqlite3
import json
from typing import Optional, Dict, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseConfig:
    def __init__(self):
        # Multiple MySQL connection configurations to try
        self.mysql_configs = [
            {
                'host': '127.0.0.1',
                'port': 3306,
                'user': 'root',
                'password': '',
                'charset': 'utf8mb4',
                'autocommit': True
            },
            {
                'host': 'localhost',
                'port': 3306,
                'user': 'root',
                'password': '',
                'charset': 'utf8mb4',
                'autocommit': True
            },
            {
                'host': '127.0.0.1',
                'port': 3306,
                'user': 'root',
                'password': 'root',
                'charset': 'utf8mb4',
                'autocommit': True
            },
            {
                'host': 'localhost',
                'port': 3306,
                'user': 'root',
                'password': 'root',
                'charset': 'utf8mb4',
                'autocommit': True
            },
            # Add more configurations for different MySQL versions
            {
                'host': '127.0.0.1',
                'port': 3307,
                'user': 'root',
                'password': '',
                'charset': 'utf8mb4',
                'autocommit': True
            },
            {
                'host': 'localhost',
                'port': 3307,
                'user': 'root',
                'password': '',
                'charset': 'utf8mb4',
                'autocommit': True
            }
        ]
        
        # Use the first config as default
        self.mysql_config = self.mysql_configs[0]
        
        # Database configurations
        self.databases = {
            'admin': {
                'name': 'aimodel',
                'description': 'Admin Panel Database',
                'tables': ['users', 'settings', 'logs', 'backups']
            },
            'server': {
                'name': 'modelsraver',
                'description': 'Main Server Database',
                'tables': ['conversations', 'models', 'sessions', 'analytics']
            },
            'main': {
                'name': 'modelsraver',
                'description': 'Primary Database',
                'tables': ['users', 'agents', 'providers', 'conversations', 'sessions', 'analytics']
            }
        }
        
        # SQLite database for local storage
        self.sqlite_db = 'zombiecoder_ai.db'
        
    def get_mysql_connection(self, database: str = None) -> Optional[mysql.connector.MySQLConnection]:
        """Get MySQL connection for specified database"""
        # Try multiple connection configurations
        for config in self.mysql_configs:
            try:
                connection_config = config.copy()
                if database:
                    connection_config['database'] = database
                    
                connection = mysql.connector.connect(**connection_config)
                logger.info(f"✅ MySQL connected to {database or 'server'} using {config['host']}:{config['port']}")
                
                # Update the working config
                self.mysql_config = config
                return connection
                
            except Exception as e:
                logger.warning(f"⚠️ MySQL connection failed with {config['host']}:{config['port']}: {e}")
                continue
        
        logger.error("❌ All MySQL connection attempts failed")
        return None
    
    def get_sqlite_connection(self) -> Optional[sqlite3.Connection]:
        """Get SQLite connection for local storage"""
        try:
            # Ensure logs directory exists
            os.makedirs('logs', exist_ok=True)
            
            connection = sqlite3.connect(self.sqlite_db)
            connection.row_factory = sqlite3.Row
            logger.info(f"✅ SQLite connected to {self.sqlite_db}")
            return connection
            
        except Exception as e:
            logger.error(f"❌ SQLite connection error: {e}")
            return None
            
    def test_connection(self, database_type: str = 'mysql', database: str = None) -> bool:
        """Test database connection"""
        if database_type == 'mysql':
            connection = self.get_mysql_connection(database)
            if connection:
                try:
                    cursor = connection.cursor()
                    cursor.execute("SELECT VERSION()")
                    version = cursor.fetchone()
                    logger.info(f"✅ MySQL Version: {version[0]}")
                    cursor.close()
                    connection.close()
                    return True
                except Exception as e:
                    logger.error(f"❌ MySQL test failed: {e}")
                    return False
        else:
            connection = self.get_sqlite_connection()
            if connection:
                try:
                    cursor = connection.cursor()
                    cursor.execute("SELECT sqlite_version()")
                    version = cursor.fetchone()
                    logger.info(f"✅ SQLite Version: {version[0]}")
                    cursor.close()
                    connection.close()
                    return True
                except Exception as e:
                    logger.error(f"❌ SQLite test failed: {e}")
                    return False
        return False
    
    def create_database(self, database_name: str) -> bool:
        """Create database if it doesn't exist"""
        try:
            # Try to connect without specifying database
            connection = self.get_mysql_connection()
            if not connection:
                return False
                
            cursor = connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
            logger.info(f"✅ Database '{database_name}' created/verified")
            cursor.close()
            connection.close()
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to create database '{database_name}': {e}")
        return False
        
    def create_tables(self, database: str = None) -> bool:
        """Create database tables if they don't exist"""
        connection = self.get_mysql_connection(database)
        if not connection:
            return False
            
        try:
            cursor = connection.cursor()
            
            # Users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    role ENUM('admin', 'editor', 'user') DEFAULT 'user',
                    status ENUM('active', 'inactive', 'suspended') DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Agents table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS agents (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    display_name VARCHAR(100),
                    personality TEXT,
                    model_preference JSON,
                    prompt_template TEXT,
                    config JSON,
                    status ENUM('active', 'inactive', 'maintenance') DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Providers table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS providers (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    type VARCHAR(50) NOT NULL,
                    api_url VARCHAR(255),
                    api_key TEXT,
                    config JSON,
                    status ENUM('active', 'inactive', 'maintenance') DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Conversations table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    agent_id INT,
                    session_id VARCHAR(100),
                    message TEXT,
                    response TEXT,
                    metadata JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (agent_id) REFERENCES agents(id)
                )
            """)
            
            # Sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sessions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    session_id VARCHAR(100) UNIQUE NOT NULL,
                    user_id INT,
                    agent_id INT,
                    status ENUM('active', 'inactive', 'expired') DEFAULT 'active',
                    metadata JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (agent_id) REFERENCES agents(id)
                )
            """)
            
            # Analytics table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS analytics (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    event_type VARCHAR(50) NOT NULL,
                    user_id INT,
                    agent_id INT,
                    provider_id INT,
                    metadata JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (agent_id) REFERENCES agents(id),
                    FOREIGN KEY (provider_id) REFERENCES providers(id)
                )
            """)
            
            connection.commit()
            logger.info("✅ Database tables created successfully")
            cursor.close()
            connection.close()
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to create tables: {e}")
            return False
                
    def insert_sample_data(self) -> bool:
        """Insert sample data for testing"""
        connection = self.get_mysql_connection()
        if not connection:
            return False
            
        try:
            cursor = connection.cursor()
            
            # Insert sample agents
            agents_data = [
                ('assistant', 'AI Assistant', 'General purpose AI assistant', 'openai', 'You are a helpful AI assistant.', '{"model": "gpt-3.5-turbo"}'),
                ('coder', 'Code Generator', 'Specialized in code generation', 'openai', 'You are an expert programmer. Generate clean, efficient code.', '{"model": "gpt-4"}'),
                ('reviewer', 'Code Reviewer', 'Expert in code analysis and review', 'openai', 'You are a code reviewer. Analyze code for issues and improvements.', '{"model": "gpt-4"}'),
                ('explainer', 'Code Explainer', 'Specialized in explaining code', 'openai', 'You are a code explainer. Explain code in simple terms.', '{"model": "gpt-3.5-turbo"}'),
                ('fixer', 'Code Fixer', 'Expert in fixing code issues', 'openai', 'You are a code fixer. Fix bugs and improve code quality.', '{"model": "gpt-4"}'),
                ('creative', 'Creative Coder', 'Creative solutions and innovative approaches', 'openai', 'You are a creative coder. Think outside the box.', '{"model": "gpt-4"}'),
                ('business', 'Business Analyst', 'Business logic and requirements analysis', 'openai', 'You are a business analyst. Analyze business requirements.', '{"model": "gpt-4"}'),
                ('learning', 'Learning Assistant', 'Educational content and tutorials', 'openai', 'You are a learning assistant. Help with education and tutorials.', '{"model": "gpt-3.5-turbo"}'),
                ('security', 'Security Expert', 'Security analysis and best practices', 'openai', 'You are a security expert. Analyze security issues.', '{"model": "gpt-4"}'),
                ('translator', 'Translator', 'Code translation and language conversion', 'openai', 'You are a translator. Translate code between languages.', '{"model": "gpt-3.5-turbo"}')
            ]
            
            cursor.executemany("""
                INSERT IGNORE INTO agents (name, display_name, personality, model_preference, prompt_template, config) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """, agents_data)
            
            # Insert sample providers
            providers_data = [
                ('openai', 'OpenAI', 'openai', 'https://api.openai.com/v1', '', '{"models": ["gpt-3.5-turbo", "gpt-4"]}'),
                ('anthropic', 'Anthropic', 'anthropic', 'https://api.anthropic.com', '', '{"models": ["claude-3-sonnet", "claude-3-opus"]}'),
                ('local', 'Local Models', 'local', 'http://localhost:11434', '', '{"models": ["llama2", "mistral"]}'),
                ('groq', 'Groq', 'groq', 'https://api.groq.com', '', '{"models": ["llama2-70b-4096", "mixtral-8x7b-32768"]}')
            ]
            
            cursor.executemany("""
                INSERT IGNORE INTO providers (name, type, api_url, api_key, config)
                VALUES (%s, %s, %s, %s, %s)
            """, providers_data)
            
            connection.commit()
            logger.info("✅ Sample data inserted successfully")
            cursor.close()
            connection.close()
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to insert sample data: {e}")
            return False
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get comprehensive system status"""
        status = {
            'mysql_connection': False,
            'sqlite_connection': False,
            'databases': {},
            'tables': {},
            'agents_count': 0,
            'providers_count': 0,
            'users_count': 0
        }
        
        # Test MySQL connection
        mysql_conn = self.get_mysql_connection()
        if mysql_conn:
            status['mysql_connection'] = True
            cursor = mysql_conn.cursor()
            
            # Check databases
            for db_name, db_info in self.databases.items():
                try:
                    cursor.execute(f"USE {db_info['name']}")
                    status['databases'][db_name] = True
                    
                    # Check tables
                    for table in db_info['tables']:
                        cursor.execute(f"SHOW TABLES LIKE '{table}'")
                        status['tables'][f"{db_name}.{table}"] = cursor.fetchone() is not None
                        
                except Exception as e:
                    status['databases'][db_name] = False
                    logger.warning(f"Database {db_name} not accessible: {e}")
            
            # Get counts
            try:
                cursor.execute("SELECT COUNT(*) FROM agents")
                status['agents_count'] = cursor.fetchone()[0]
                
                cursor.execute("SELECT COUNT(*) FROM providers")
                status['providers_count'] = cursor.fetchone()[0]
                
                cursor.execute("SELECT COUNT(*) FROM users")
                status['users_count'] = cursor.fetchone()[0]
                
            except Exception as e:
                logger.warning(f"Could not get counts: {e}")
            
            cursor.close()
            mysql_conn.close()
        
        # Test SQLite connection
        sqlite_conn = self.get_sqlite_connection()
        if sqlite_conn:
            status['sqlite_connection'] = True
            sqlite_conn.close()
        
        return status

# Global instance
db_config = DatabaseConfig()

if __name__ == "__main__":
    print("🔧 Testing database configuration...")
    
    if db_config.test_connection():
        print("📊 Creating database tables...")
        if db_config.create_tables():
            print("📝 Inserting sample data...")
            db_config.insert_sample_data()
            print("✅ Database setup completed!")
        else:
            print("❌ Failed to create tables")
    else:
        print("❌ Database connection failed") 