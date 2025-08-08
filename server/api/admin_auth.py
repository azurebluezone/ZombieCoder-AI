#!/usr/bin/env python3
"""
Admin authentication API endpoints
"""

from flask import Blueprint, request, jsonify
import mysql.connector
from mysql.connector import Error
import hashlib
import json
from datetime import datetime

admin_auth = Blueprint('admin_auth', __name__)

class AdminAuth:
    def __init__(self):
        self.config = {
            'host': '127.0.0.1',
            'port': 3306,
            'database': 'modelsraver',
            'user': 'root',
            'password': '',
            'charset': 'utf8mb4',
            'autocommit': True,
            'use_unicode': True,
            'collation': 'utf8mb4_unicode_ci'
        }
    
    def get_connection(self):
        """Get MySQL database connection"""
        try:
            connection = mysql.connector.connect(**self.config)
            if connection.is_connected():
                return connection
        except Error as e:
            print(f"Database connection error: {e}")
            return None
    
    def hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_user(self, username, password):
        """Verify user credentials"""
        connection = self.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            # Get user by username
            cursor.execute("""
                SELECT id, username, email, password_hash, role, status, created_at
                FROM users 
                WHERE username = %s AND status = 'active'
            """, (username,))
            
            user = cursor.fetchone()
            
            if user and user['password_hash'] == self.hash_password(password):
                # Update last login
                cursor.execute("""
                    UPDATE users 
                    SET updated_at = CURRENT_TIMESTAMP 
                    WHERE id = %s
                """, (user['id'],))
                connection.commit()
                
                return {
                    'id': user['id'],
                    'username': user['username'],
                    'email': user['email'],
                    'role': user['role'],
                    'status': user['status'],
                    'created_at': user['created_at'].isoformat() if user['created_at'] else None
                }
            
            cursor.close()
            connection.close()
            return None
            
        except Error as e:
            print(f"User verification error: {e}")
            return None
    
    def get_user_stats(self):
        """Get user statistics"""
        connection = self.get_connection()
        if not connection:
            return {}
        
        try:
            cursor = connection.cursor(dictionary=True)
            
            # Get total users
            cursor.execute("SELECT COUNT(*) as total FROM users")
            total_users = cursor.fetchone()['total']
            
            # Get active users
            cursor.execute("SELECT COUNT(*) as active FROM users WHERE status = 'active'")
            active_users = cursor.fetchone()['active']
            
            # Get admin users
            cursor.execute("SELECT COUNT(*) as admins FROM users WHERE role = 'admin'")
            admin_users = cursor.fetchone()['admins']
            
            cursor.close()
            connection.close()
            
            return {
                'total_users': total_users,
                'active_users': active_users,
                'admin_users': admin_users
            }
            
        except Error as e:
            print(f"Stats error: {e}")
            return {}

# Initialize auth handler
auth_handler = AdminAuth()

@admin_auth.route('/api/admin/auth', methods=['POST'])
def admin_login():
    """Admin login endpoint"""
    try:
        data = request.get_json()
        username = data.get('username', '')
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({
                'success': False,
                'error': 'Username and password are required'
            }), 400
        
        # Verify user
        user = auth_handler.verify_user(username, password)
        
        if user:
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'data': user,
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Login error: {str(e)}'
        }), 500

@admin_auth.route('/api/admin/stats', methods=['GET'])
def admin_stats():
    """Get admin dashboard statistics"""
    try:
        stats = auth_handler.get_user_stats()
        
        return jsonify({
            'success': True,
            'data': stats,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Stats error: {str(e)}'
        }), 500

@admin_auth.route('/api/admin/users', methods=['GET'])
def get_users():
    """Get all users"""
    connection = auth_handler.get_connection()
    if not connection:
        return jsonify({
            'success': False,
            'error': 'Database connection failed'
        }), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT id, username, email, role, status, created_at, updated_at
            FROM users 
            ORDER BY created_at DESC
        """)
        
        users = cursor.fetchall()
        
        # Convert datetime objects to strings
        for user in users:
            if user['created_at']:
                user['created_at'] = user['created_at'].isoformat()
            if user['updated_at']:
                user['updated_at'] = user['updated_at'].isoformat()
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': users,
            'timestamp': datetime.now().isoformat()
        })
        
    except Error as e:
        return jsonify({
            'success': False,
            'error': f'Database error: {str(e)}'
        }), 500

@admin_auth.route('/api/admin/database/status', methods=['GET'])
def database_status():
    """Get database status"""
    connection = auth_handler.get_connection()
    if not connection:
        return jsonify({
            'success': False,
            'error': 'Database connection failed'
        }), 500
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Get database info
        cursor.execute("SELECT VERSION() as version")
        version = cursor.fetchone()['version']
        
        # Get table counts
        cursor.execute("""
            SELECT 
                TABLE_NAME as table_name,
                TABLE_ROWS as rows,
                ROUND(((DATA_LENGTH + INDEX_LENGTH) / 1024 / 1024), 2) as size_mb
            FROM information_schema.TABLES 
            WHERE TABLE_SCHEMA = %s
        """, (auth_handler.config['database'],))
        
        tables = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': {
                'status': 'connected',
                'host': auth_handler.config['host'],
                'port': auth_handler.config['port'],
                'database': auth_handler.config['database'],
                'version': version,
                'tables': tables
            },
            'timestamp': datetime.now().isoformat()
        })
        
    except Error as e:
        return jsonify({
            'success': False,
            'error': f'Database error: {str(e)}'
        }), 500 