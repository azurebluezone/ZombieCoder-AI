#!/usr/bin/env python3
"""
Admin authentication API endpoints using SQLite
"""

from flask import Blueprint, request, jsonify
import sqlite3
import hashlib
import json
from datetime import datetime
import os

admin_auth = Blueprint('admin_auth', __name__)

class AdminAuthSQLite:
    def __init__(self):
        self.db_path = 'zombiecoder_admin.db'
        
    def get_connection(self):
        """Get SQLite database connection"""
        try:
            connection = sqlite3.connect(self.db_path)
            connection.row_factory = sqlite3.Row  # Enable dictionary-like access
            return connection
        except Exception as e:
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
            cursor = connection.cursor()
            
            # Get user by username
            cursor.execute("""
                SELECT id, username, email, password_hash, role, status, created_at
                FROM users 
                WHERE username = ? AND status = 'active'
            """, (username,))
            
            user = cursor.fetchone()
            
            if user and user['password_hash'] == self.hash_password(password):
                # Update last login
                cursor.execute("""
                    UPDATE users 
                    SET updated_at = CURRENT_TIMESTAMP 
                    WHERE id = ?
                """, (user['id'],))
                connection.commit()
                
                return {
                    'id': user['id'],
                    'username': user['username'],
                    'email': user['email'],
                    'role': user['role'],
                    'status': user['status'],
                    'created_at': user['created_at']
                }
            
            cursor.close()
            connection.close()
            return None
            
        except Exception as e:
            print(f"User verification error: {e}")
            return None
    
    def get_user_stats(self):
        """Get user statistics"""
        connection = self.get_connection()
        if not connection:
            return {}
        
        try:
            cursor = connection.cursor()
            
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
            
        except Exception as e:
            print(f"Stats error: {e}")
            return {}

# Initialize auth handler
auth_handler = AdminAuthSQLite()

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
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT id, username, email, role, status, created_at, updated_at
            FROM users 
            ORDER BY created_at DESC
        """)
        
        users = cursor.fetchall()
        
        # Convert to list of dictionaries
        user_list = []
        for user in users:
            user_dict = dict(user)
            user_list.append(user_dict)
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': user_list,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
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
        cursor = connection.cursor()
        
        # Get SQLite version
        cursor.execute("SELECT sqlite_version() as version")
        version = cursor.fetchone()['version']
        
        # Get table counts
        cursor.execute("""
            SELECT name as table_name FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """)
        
        tables = cursor.fetchall()
        table_info = []
        
        for table in tables:
            table_name = table['table_name']
            cursor.execute(f"SELECT COUNT(*) as count FROM {table_name}")
            count = cursor.fetchone()['count']
            table_info.append({
                'table_name': table_name,
                'rows': count,
                'size_mb': 0  # SQLite doesn't provide size info easily
            })
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'data': {
                'status': 'connected',
                'database': auth_handler.db_path,
                'version': version,
                'tables': table_info
            },
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Database error: {str(e)}'
        }), 500 