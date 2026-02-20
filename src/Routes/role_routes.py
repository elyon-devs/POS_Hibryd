from flask import Blueprint
from Controller.role_controller import (get_roles)

role_bp = Blueprint("roles", __name__)


role_bp.route("/", methods=["GET"])(get_roles)
