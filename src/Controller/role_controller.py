from flask import request, jsonify
from Services.role_services import RoleService
from config.db import get_connection

role_service = RoleService(get_connection)


def get_roles():
    roles = role_service.get_all_roles()
    return jsonify(roles), 200


def get_role(role_id):
    role = role_service.get_role_by_id(role_id)

    if not role:
        return jsonify({"error": "Role not found"}), 404

    return jsonify(role), 200


def create_role():
    data = request.get_json()
    name = data.get("name")

    result = role_service.create_role(name)
    return jsonify(result), 201

def update_role():
    data = request.get_json()
    name = data.get("name")
    result = role_service.update_role(name)
    return jsonify(result), 200

def delete_role():
    data = request.get_json()
    role_id = data.get("role_id")
    result = role_service.delete_role(role_id)
    return jsonify(result), 200