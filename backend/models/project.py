from bson import ObjectId
from datetime import datetime
from database import get_db

class Project:
    @staticmethod
    def create(name, description, owner_id):
        db = get_db()

        project_data = {
            'name': name,
            'description': description,
            'owner_id': ObjectId(owner_id),
            'members': [{'user_id': ObjectId(owner_id), 'role': 'Admin'}],
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }

        result = db.projects.insert_one(project_data)
        return str(result.inserted_id), None

    @staticmethod
    def find_by_id(project_id):
        db = get_db()
        try:
            return db.projects.find_one({'_id': ObjectId(project_id)})
        except:
            return None

    @staticmethod
    def find_by_owner(owner_id):
        db = get_db()
        try:
            return list(db.projects.find({'owner_id': ObjectId(owner_id)}))
        except:
            return []

    @staticmethod
    def find_user_projects(user_id):
        db = get_db()
        try:
            return list(db.projects.find({
                'members.user_id': ObjectId(user_id)
            }))
        except:
            return []

    @staticmethod
    def update(project_id, name, description):
        db = get_db()
        try:
            db.projects.update_one(
                {'_id': ObjectId(project_id)},
                {
                    '$set': {
                        'name': name,
                        'description': description,
                        'updated_at': datetime.utcnow()
                    }
                }
            )
            return True
        except:
            return False

    @staticmethod
    def delete(project_id):
        db = get_db()
        try:
            db.projects.delete_one({'_id': ObjectId(project_id)})
            db.tasks.delete_many({'project_id': ObjectId(project_id)})
            return True
        except:
            return False

    @staticmethod
    def add_member(project_id, user_id, role='Member'):
        db = get_db()
        try:
            project = db.projects.find_one({'_id': ObjectId(project_id)})

            if not project:
                return False, "Project not found"

            for member in project['members']:
                if member['user_id'] == ObjectId(user_id):
                    return False, "User already a member"

            db.projects.update_one(
                {'_id': ObjectId(project_id)},
                {'$push': {'members': {'user_id': ObjectId(user_id), 'role': role}}}
            )
            return True, None
        except Exception as e:
            return False, str(e)

    @staticmethod
    def remove_member(project_id, user_id):
        db = get_db()
        try:
            db.projects.update_one(
                {'_id': ObjectId(project_id)},
                {'$pull': {'members': {'user_id': ObjectId(user_id)}}}
            )
            return True
        except:
            return False

    @staticmethod
    def get_user_role(project_id, user_id):
        db = get_db()
        try:
            project = db.projects.find_one({'_id': ObjectId(project_id)})
            if not project:
                return None

            for member in project['members']:
                if member['user_id'] == ObjectId(user_id):
                    return member['role']
            return None
        except:
            return None

    @staticmethod
    def to_dict(project, include_members=True):
        if not project:
            return None

        data = {
            'id': str(project['_id']),
            'name': project['name'],
            'description': project['description'],
            'owner_id': str(project['owner_id']),
            'created_at': project['created_at'].isoformat(),
            'updated_at': project['updated_at'].isoformat()
        }

        if include_members:
            db = get_db()
            members = []
            for member in project['members']:
                try:
                    user = db.users.find_one({'_id': member['user_id']})
                except Exception:
                    user = None

                members.append({
                    'user_id': str(member['user_id']),
                    'role': member['role'],
                    'name': user['name'] if user else None,
                    'email': user['email'] if user else None
                })

            data['members'] = members

        return data
