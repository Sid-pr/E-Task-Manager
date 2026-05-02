#!/usr/bin/env python3
"""
Script to create an admin user for the Team Task Manager application.
Run this script from the backend directory.
"""

import os
import bcrypt
from datetime import datetime
from pymongo import MongoClient

def create_admin_user():
    # Use the same MongoDB URI as the app
    mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/task_manager')

    try:
        # Connect to MongoDB
        client = MongoClient(mongodb_uri)
        db = client.task_manager

        # Check if admin user already exists
        existing_admin = db.users.find_one({'role': 'Admin'})
        if existing_admin:
            print(f"Admin user already exists: {existing_admin['email']}")
            return

        # Get admin credentials from environment or prompt
        admin_email = os.getenv('ADMIN_EMAIL', 'admin@example.com')
        admin_password = os.getenv('ADMIN_PASSWORD', 'admin123')
        admin_name = os.getenv('ADMIN_NAME', 'Admin User')

        # Hash the password
        hashed_password = bcrypt.hashpw(admin_password.encode('utf-8'), bcrypt.gensalt())

        # Create admin user
        admin_data = {
            'email': admin_email,
            'password': hashed_password,
            'name': admin_name,
            'role': 'Admin',
            'created_at': datetime.utcnow()
        }

        result = db.users.insert_one(admin_data)
        print(f"Admin user created successfully!")
        print(f"Email: {admin_email}")
        print(f"Password: {admin_password}")
        print(f"User ID: {result.inserted_id}")

    except Exception as e:
        print(f"Error creating admin user: {e}")
    finally:
        if 'client' in locals():
            client.close()

if __name__ == '__main__':
    create_admin_user()