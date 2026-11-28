from flask import request, jsonify, Blueprint
from marshmallow import ValidationError

from ..schemas.user_schema import UserCreateSchema, UserResponseSchema, UserUpdateSchema
from ..services import UserService
from ..repositories.user_repo import get_user_by_id
user_bp = Blueprint("users", __name__, url_prefix="/users")

# ============= faile message helper ==========================
def _failed_message(status=None, u_id=None, error=None):
    response = {}

    if status == 404:
        response = {
            "message": f"User with ID {u_id} was not found" if u_id else "User not found.",
            "error": error if error else "file not found.",
            "status": 404,
        }
    elif status == 422:
        response = {
            "message": "Invalid or missing JSON payload.",
            "error": error.messages if error else "Invalid data",
            "status": 422
        }
    return response

@user_bp.get("/")
def index():
    response = UserResponseSchema(many=True)
    users = UserService.get_all()
    user_res = response.dump(users)
    if not user_res:
        return jsonify(_failed_message(status=404)), 404

    return jsonify(user_res), 200

@user_bp.get("/<int:user_id>")
def detail(user_id: int):
    response = UserResponseSchema()
    user = UserService.get_by_id(user_id)

    if not user:
        return jsonify(_failed_message(status=404, u_id=user_id)), 404

    user_res = response.dump(user)
    return jsonify(user_res), 200

@user_bp.post("/create")
def create():
    response = UserResponseSchema()
    schema = UserCreateSchema()
    try:
        data = schema.load(request.get_json())

        password = data.pop("password")
        data.pop("confirmation_password")
        role_id = data.pop("role_id", None)

        user = UserService.create(data, role_id, password)
        user_res = response.dump(user)

        return jsonify(user_res), 201

    except ValidationError as err:
        return jsonify(_failed_message(status=422, error=err)), 422

@user_bp.put("/edit/<int:user_id>")
def edit(user_id: int):
    try:
        response = UserResponseSchema()
        user = UserService.get_by_id(user_id)
        schema = UserUpdateSchema()
        if not user:
            return jsonify(_failed_message(status=404, u_id=user_id)), 404

        data = schema.load(request.get_json())
        role_id = data.pop("role_id", None)
        
        u_user = UserService.update(user=user, data=data, role_id=role_id)
        user_res = response.dump(u_user)
        return jsonify(user_res), 200
    except ValidationError as error:
        return jsonify(_failed_message(status=422, error=error)), 422

@user_bp.delete("/delete/<int:user_id>")
def delete(user_id: int):
    user = UserService.get_by_id(user_id)
    if not user:
        return jsonify(_failed_message(status=404, u_id=user_id)), 404
    
    UserService.delete(user)
    return jsonify({"message": "User deleted successfully."}), 200
