from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify
from models import User
from bson import ObjectId

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        verify_jwt_in_request()
        user_id = get_jwt_identity()
        user = User.find_by_id(user_id)

        if not user or user['role'] != 'Admin':
            return jsonify({'error': 'Admin access required'}), 403

        return f(*args, **kwargs)
    return decorated_function

def project_admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        verify_jwt_in_request()
        user_id = get_jwt_identity()
        project_id = kwargs.get('project_id')

        if not project_id:
            return jsonify({'error': 'Project ID required'}), 400

        from models import Project
        role = Project.get_user_role(project_id, user_id)

        if role != 'Admin':
            return jsonify({'error': 'Admin access required for this project'}), 403

        return f(*args, **kwargs)
    return decorated_function
