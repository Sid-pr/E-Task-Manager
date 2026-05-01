from pymongo import MongoClient
import os

client = None
db = None

def init_db(uri):
    global client, db
    client = MongoClient(uri)
    db = client.task_manager

    # Create indexes for better performance
    db.users.create_index('email', unique=True)
    db.projects.create_index('owner_id')
    db.projects.create_index('members.user_id')
    db.tasks.create_index('project_id')
    db.tasks.create_index('assigned_to_id')
    db.tasks.create_index('created_by_id')

    return db

def get_db():
    return db
