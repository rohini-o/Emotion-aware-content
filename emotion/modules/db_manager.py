import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path='user_data.db'):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Initialize the database with users and user_progress tables"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # User credentials table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT,
                created_at TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')

        # Migration: Add email and last_login if they don't exist (SQLite legacy)
        try:
            cursor.execute('ALTER TABLE users ADD COLUMN email TEXT')
        except sqlite3.OperationalError: pass # Already exists
        try:
            cursor.execute('ALTER TABLE users ADD COLUMN last_login TIMESTAMP')
        except sqlite3.OperationalError: pass # Already exists
        
        # User session/progress table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                features_used TEXT,
                current_plan TEXT,
                last_updated TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
        print(f"Database initialized at {self.db_path}")

    def create_user(self, username, password, email=None):
        """Register a new user"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute('''
                INSERT INTO users (username, password, email, created_at)
                VALUES (?, ?, ?, ?)
            ''', (username, password, email, now))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False

    def validate_login(self, username, password):
        """Check credentials for login"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT password FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        
        if row and row[0] == password:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute('UPDATE users SET last_login = ? WHERE username = ?', (now, username))
            conn.commit()
            conn.close()
            return True
        conn.close()
        return False

    def get_all_users(self):
        """Retrieve all registered users"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, email, created_at, last_login FROM users')
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_all_progress(self):
        """Retrieve all user progress records"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, features_used, current_plan, last_updated FROM user_progress')
        rows = cursor.fetchall()
        conn.close()
        return rows

    def save_or_update_progress(self, username, features_used, current_plan):
        """Save or update user progress in the database"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Check if user exists in progress table
        cursor.execute('SELECT features_used FROM user_progress WHERE username = ?', (username,))
        row = cursor.fetchone()
        
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if row:
            # Update existing user session
            existing_features = set(row[0].split(',')) if row[0] else set()
            new_features = set(features_used.split(',')) if features_used else set()
            combined_features = ",".join(sorted(existing_features.union(new_features)))
            
            cursor.execute('''
                UPDATE user_progress 
                SET features_used = ?, current_plan = ?, last_updated = ? 
                WHERE username = ?
            ''', (combined_features, current_plan, now, username))
        else:
            # Insert new user session
            cursor.execute('''
                INSERT INTO user_progress (username, features_used, current_plan, last_updated)
                VALUES (?, ?, ?, ?)
            ''', (username, features_used, current_plan, now))
            
        conn.commit()
        conn.close()
        return True

    def get_user_progress(self, username):
        """Fetch progress for a specific user"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM user_progress WHERE username = ?', (username,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                'id': row[0],
                'username': row[1],
                'features_used': row[2],
                'current_plan': row[3],
                'last_updated': row[4]
            }
        return None

    def get_all_progress(self):
        """Showcase: Get all entries to verify DB growth"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM user_progress ORDER BY last_updated DESC')
        rows = cursor.fetchall()
        conn.close()
        return rows
