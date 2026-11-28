from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from ..services import RoleService
from ..schemas import RoleResponseSchema, RoleCreateSchema, RoleUpdateSchema

role_bp = Blueprint("roles", __name__, url_prefix="/roles")

# =================== failed helper ==========================
def _failed_message(status=None, r_id=None, error=None):
    
    if status == 422:
        response = {
            "message": "Role Created failed, Please try again." if not r_id else "Role Updated failed, Please try again.",
            "error": "Invalid or missing fields." if not error else error,
            "status": status
        }

    if status == 404:
        response = {
            "message": f"Role with id {r_id} was not found." if r_id else "Role not found.",
            "error": "file not found.",
            "status": status
        }

    return response

@role_bp.get("/")
def index():
    response = RoleResponseSchema(many=True)
    roles = RoleService.get_all()
    if not roles:
        return jsonify(_failed_message(status=404)), 404
    
    return jsonify(response.dump(roles)), 200

@role_bp.get("/<int:role_id>")
def detail(role_id: int):
    response = RoleResponseSchema()
    role = RoleService.get_by_id(role_id)
    if not role:
        return jsonify(_failed_message(status=404, r_id=role_id)), 404
     
    return jsonify(response.dump(role)), 200

@role_bp.post("/create")
def create():
    try:
        response = RoleResponseSchema()
        schema = RoleCreateSchema()
        data = schema.load(request.get_json())
        permission_ids = data.pop("permission_ids", None)

        role = RoleService.create(data, permission_ids)

        return jsonify(response.dump(role)), 201
        
    except ValidationError as error:
        return jsonify(status=422, error=error.messages), 422


@role_bp.put("/edit/<int:role_id>")
def edit(role_id: int):
    try:
        role = RoleService.get_by_id(role_id)
        if not role:
            return jsonify(_failed_message(status=404, r_id=role_id)), 404

        schema = RoleUpdateSchema(role_id)
        data = schema.load(request.get_json())
        permission_ids = data.pop("permission_ids", None)
        
        RoleService.update(role=role, permission_ids=permission_ids, data=data)
        response = jsonify({"message": "Role updated successfully", "status": 200})

        return response, 200
    except ValidationError as error:
        return jsonify(_failed_message(status=422, error=error.messages)), 422


@role_bp.delete("/delete/<int:role_id>")
def delete(role_id: int):
    try:
        role = RoleService.get_by_id(role_id)
        if not role:
            return jsonify(_failed_message(status=404, r_id=role_id)), 404

        RoleService.delete(role)
        return jsonify({"message": "Role deleted successfully."}), 200
    except Exception as e:
        return jsonify({"message": "Role deleted failed, Please try again."})
