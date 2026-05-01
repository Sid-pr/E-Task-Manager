from bson import ObjectId
from datetime import datetime
from database import get_db

class Task:
    STATUSES = ['Todo', 'In Progress', 'Done']
    PRIORITIES = ['Low', 'Medium', 'High']

    @staticmethod
    def create(title, description, project_id, assigned_to_id, created_by_id, priority='Medium', due_date=None):
        db = get_db()

        task_data = {
            'title': title,
            'description': description,
            'project_id': ObjectId(project_id),
            'assigned_to_id': ObjectId(assigned_to_id) if assigned_to_id else None,
            'created_by_id': ObjectId(created_by_id),
            'status': 'Todo',
            'priority': priority,
            'due_date': datetime.fromisoformat(due_date) if due_date else None,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }

        result = db.tasks.insert_one(task_data)
        return str(result.inserted_id), None

    @staticmethod
    def find_by_id(task_id):
        db = get_db()
        try:
            return db.tasks.find_one({'_id': ObjectId(task_id)})
        except:
            return None

    @staticmethod
    def find_by_project(project_id):
        db = get_db()
        try:
            return list(db.tasks.find({'project_id': ObjectId(project_id)}))
        except:
            return []

    @staticmethod
    def find_user_tasks(user_id):
        db = get_db()
        try:
            return list(db.tasks.find({
                '$or': [
                    {'assigned_to_id': ObjectId(user_id)},
                    {'created_by_id': ObjectId(user_id)}
                ]
            }))
        except:
            return []

    @staticmethod
    def update(task_id, title=None, description=None, priority=None, due_date=None, assigned_to_id=None):
        db = get_db()
        try:
            update_data = {'updated_at': datetime.utcnow()}

            if title:
                update_data['title'] = title
            if description is not None:
                update_data['description'] = description
            if priority:
                update_data['priority'] = priority
            if due_date:
                update_data['due_date'] = datetime.fromisoformat(due_date)
            if assigned_to_id:
                update_data['assigned_to_id'] = ObjectId(assigned_to_id)

            db.tasks.update_one(
                {'_id': ObjectId(task_id)},
                {'$set': update_data}
            )
            return True
        except:
            return False

    @staticmethod
    def update_status(task_id, status):
        db = get_db()
        try:
            if status not in Task.STATUSES:
                return False

            db.tasks.update_one(
                {'_id': ObjectId(task_id)},
                {'$set': {
                    'status': status,
                    'updated_at': datetime.utcnow()
                }}
            )
            return True
        except:
            return False

    @staticmethod
    def delete(task_id):
        db = get_db()
        try:
            db.tasks.delete_one({'_id': ObjectId(task_id)})
            return True
        except:
            return False

    @staticmethod
    def to_dict(task):
        if not task:
            return None

        return {
            'id': str(task['_id']),
            'title': task['title'],
            'description': task['description'],
            'project_id': str(task['project_id']),
            'assigned_to_id': str(task['assigned_to_id']) if task.get('assigned_to_id') else None,
            'created_by_id': str(task['created_by_id']),
            'status': task['status'],
            'priority': task['priority'],
            'due_date': task['due_date'].isoformat() if task.get('due_date') else None,
            'created_at': task['created_at'].isoformat(),
            'updated_at': task['updated_at'].isoformat()
        }
