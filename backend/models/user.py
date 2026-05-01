from bson import ObjectId
from datetime import datetime
import bcrypt
from database import get_db

class User:
    ROLES = ['Admin', 'Member']

    @staticmethod
    def create(email, password, name):
        db = get_db()

        if db.users.find_one({'email': email}):
            return None, "Email already exists"

        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        user_data = {
            'email': email,
            'password': hashed_password,
            'name': name,
            'role': 'Member',
            'created_at': datetime.utcnow()
        }

        result = db.users.insert_one(user_data)
        return str(result.inserted_id), None

    @staticmethod
    def find_by_email(email):
        db = get_db()
        return db.users.find_one({'email': email})

    @staticmethod
    def find_by_id(user_id):
        db = get_db()
        try:
            return db.users.find_one({'_id': ObjectId(user_id)})
        except:
            return None

    @staticmethod
    def verify_password(user, password):
        return bcrypt.checkpw(password.encode('utf-8'), user['password'])

    @staticmethod
    def to_dict(user):
        if not user:
            return None
        return {
            'id': str(user['_id']),
            'email': user['email'],
            'name': user['name'],
            'role': user['role'],
            'created_at': user['created_at'].isoformat()
        }
