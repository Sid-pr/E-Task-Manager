import re
from datetime import datetime

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    return True, None

def validate_project_data(data):
    if not data.get('name') or not isinstance(data['name'], str):
        return False, "Project name is required and must be a string"

    if 'description' in data and not isinstance(data['description'], str):
        return False, "Description must be a string"

    return True, None

def validate_task_data(data):
    if not data.get('title') or not isinstance(data['title'], str):
        return False, "Task title is required and must be a string"

    if 'description' in data and not isinstance(data['description'], str):
        return False, "Description must be a string"

    if 'priority' in data and data['priority'] not in ['Low', 'Medium', 'High']:
        return False, "Priority must be Low, Medium, or High"

    if 'due_date' in data and data['due_date']:
        try:
            datetime.fromisoformat(data['due_date'])
        except:
            return False, "Invalid due_date format. Use ISO format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)"

    return True, None
