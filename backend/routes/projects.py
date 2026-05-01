from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Project, User
from middleware.auth import project_admin_required
from utils.validators import validate_project_data

projects_bp = Blueprint('projects', __name__, url_prefix='/api/projects')

@projects_bp.route('', methods=['GET'])
@jwt_required()
def get_user_projects():
    user_id = get_jwt_identity()
    projects = Project.find_user_projects(user_id)

    return jsonify({
        'projects': [Project.to_dict(p) for p in projects]
    }), 200

@projects_bp.route('', methods=['POST'])
@jwt_required()
def create_project():
    user_id = get_jwt_identity()
    data = request.get_json()

    is_valid, error = validate_project_data(data)
    if not is_valid:
        return jsonify({'error': error}), 400

    project_id, error = Project.create(
        data['name'],
        data.get('description', ''),
        user_id
    )

    if error:
        return jsonify({'error': error}), 400

    project = Project.find_by_id(project_id)

    return jsonify({
        'message': 'Project created successfully',
        'project': Project.to_dict(project)
    }), 201

@projects_bp.route('/<project_id>', methods=['GET'])
@jwt_required()
def get_project(project_id):
    user_id = get_jwt_identity()
    project = Project.find_by_id(project_id)

    if not project:
        return jsonify({'error': 'Project not found'}), 404

    user_role = Project.get_user_role(project_id, user_id)
    if not user_role:
        return jsonify({'error': 'Access denied'}), 403

    return jsonify(Project.to_dict(project)), 200

@projects_bp.route('/<project_id>', methods=['PUT'])
@project_admin_required
def update_project(project_id):
    data = request.get_json()

    is_valid, error = validate_project_data(data)
    if not is_valid:
        return jsonify({'error': error}), 400

    success = Project.update(project_id, data['name'], data.get('description', ''))

    if not success:
        return jsonify({'error': 'Failed to update project'}), 400

    project = Project.find_by_id(project_id)
    return jsonify({
        'message': 'Project updated successfully',
        'project': Project.to_dict(project)
    }), 200

@projects_bp.route('/<project_id>', methods=['DELETE'])
@project_admin_required
def delete_project(project_id):
    success = Project.delete(project_id)

    if not success:
        return jsonify({'error': 'Failed to delete project'}), 400

    return jsonify({'message': 'Project deleted successfully'}), 200

@projects_bp.route('/<project_id>/members', methods=['POST'])
@project_admin_required
def add_member(project_id):
    data = request.get_json()

    if not data.get('user_email'):
        return jsonify({'error': 'User email is required'}), 400

    user = User.find_by_email(data['user_email'])

    if not user:
        return jsonify({'error': 'User not found'}), 404

    success, error = Project.add_member(
        project_id,
        str(user['_id']),
        data.get('role', 'Member')
    )

    if not success:
        return jsonify({'error': error}), 400

    project = Project.find_by_id(project_id)
    return jsonify({
        'message': 'Member added successfully',
        'project': Project.to_dict(project)
    }), 200

@projects_bp.route('/<project_id>/members/<user_id>', methods=['DELETE'])
@project_admin_required
def remove_member(project_id, user_id):
    success = Project.remove_member(project_id, user_id)

    if not success:
        return jsonify({'error': 'Failed to remove member'}), 400

    project = Project.find_by_id(project_id)
    return jsonify({
        'message': 'Member removed successfully',
        'project': Project.to_dict(project)
    }), 200
