from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Task, Project, User
from utils.validators import validate_task_data
from bson import ObjectId

tasks_bp = Blueprint('tasks', __name__, url_prefix='/api')

@tasks_bp.route('/projects/<project_id>/tasks', methods=['GET'])
@jwt_required()
def get_project_tasks(project_id):
    user_id = get_jwt_identity()

    user_role = Project.get_user_role(project_id, user_id)
    if not user_role:
        return jsonify({'error': 'Access denied'}), 403

    tasks = Task.find_by_project(project_id)

    return jsonify({
        'tasks': [Task.to_dict(t) for t in tasks]
    }), 200

@tasks_bp.route('/projects/<project_id>/tasks', methods=['POST'])
@jwt_required()
def create_task(project_id):
    user_id = get_jwt_identity()
    data = request.get_json()

    user_role = Project.get_user_role(project_id, user_id)
    if not user_role:
        return jsonify({'error': 'Access denied'}), 403

    is_valid, error = validate_task_data(data)
    if not is_valid:
        return jsonify({'error': error}), 400

    task_id, error = Task.create(
        data['title'],
        data.get('description', ''),
        project_id,
        data.get('assigned_to_id'),
        user_id,
        data.get('priority', 'Medium'),
        data.get('due_date')
    )

    if error:
        return jsonify({'error': error}), 400

    task = Task.find_by_id(task_id)

    return jsonify({
        'message': 'Task created successfully',
        'task': Task.to_dict(task)
    }), 201

@tasks_bp.route('/tasks/<task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    user_id = get_jwt_identity()
    task = Task.find_by_id(task_id)

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    user_role = Project.get_user_role(str(task['project_id']), user_id)
    if not user_role:
        return jsonify({'error': 'Access denied'}), 403

    return jsonify(Task.to_dict(task)), 200

@tasks_bp.route('/tasks/<task_id>', methods=['PUT'])
@jwt_required()
def update_task(task_id):
    user_id = get_jwt_identity()
    data = request.get_json()

    task = Task.find_by_id(task_id)

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    if str(task['created_by_id']) != user_id and str(task.get('assigned_to_id')) != user_id:
        return jsonify({'error': 'Unauthorized to update this task'}), 403

    is_valid, error = validate_task_data(data)
    if not is_valid:
        return jsonify({'error': error}), 400

    success = Task.update(
        task_id,
        data.get('title'),
        data.get('description'),
        data.get('priority'),
        data.get('due_date'),
        data.get('assigned_to_id')
    )

    if not success:
        return jsonify({'error': 'Failed to update task'}), 400

    task = Task.find_by_id(task_id)

    return jsonify({
        'message': 'Task updated successfully',
        'task': Task.to_dict(task)
    }), 200

@tasks_bp.route('/tasks/<task_id>/status', methods=['PATCH'])
@jwt_required()
def update_task_status(task_id):
    user_id = get_jwt_identity()
    data = request.get_json()

    task = Task.find_by_id(task_id)

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    if str(task['created_by_id']) != user_id and str(task.get('assigned_to_id')) != user_id:
        return jsonify({'error': 'Unauthorized to update this task'}), 403

    status = data.get('status')

    if not status:
        return jsonify({'error': 'Status is required'}), 400

    success = Task.update_status(task_id, status)

    if not success:
        return jsonify({'error': 'Invalid status'}), 400

    task = Task.find_by_id(task_id)

    return jsonify({
        'message': 'Task status updated successfully',
        'task': Task.to_dict(task)
    }), 200

@tasks_bp.route('/tasks/<task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()
    task = Task.find_by_id(task_id)

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    if str(task['created_by_id']) != user_id:
        return jsonify({'error': 'Only task creator can delete'}), 403

    success = Task.delete(task_id)

    if not success:
        return jsonify({'error': 'Failed to delete task'}), 400

    return jsonify({'message': 'Task deleted successfully'}), 200

@tasks_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard():
    user_id = get_jwt_identity()

    tasks = Task.find_user_tasks(user_id)

    assigned_tasks = [t for t in tasks if t.get('assigned_to_id') and str(t['assigned_to_id']) == user_id]
    created_tasks = [t for t in tasks if str(t['created_by_id']) == user_id]

    completed_count = len([t for t in assigned_tasks if t['status'] == 'Done'])
    in_progress_count = len([t for t in assigned_tasks if t['status'] == 'In Progress'])
    todo_count = len([t for t in assigned_tasks if t['status'] == 'Todo'])

    from datetime import datetime
    overdue_tasks = [
        t for t in assigned_tasks
        if t.get('due_date') and t['due_date'] < datetime.utcnow() and t['status'] != 'Done'
    ]

    return jsonify({
        'stats': {
            'total_assigned': len(assigned_tasks),
            'completed': completed_count,
            'in_progress': in_progress_count,
            'todo': todo_count,
            'overdue': len(overdue_tasks)
        },
        'assigned_tasks': [Task.to_dict(t) for t in assigned_tasks[:10]],
        'overdue_tasks': [Task.to_dict(t) for t in overdue_tasks],
        'total_created': len(created_tasks)
    }), 200
