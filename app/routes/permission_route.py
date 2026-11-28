from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from ..services import PermissionService
from ..schemas import PermissionCreateSchema, PermissionUpdateSchema, PermissionResponseSchema

permission_bp = Blueprint("permissions", __name__, url_prefix="/permissions")

# ================= File not found helper. ===============================================================
def _file_not_found(p_id=None):
    return {
        "message": f"Permissio with ID {p_id} was not found." if p_id else "Permission not found.",
        "error": "file not found.",
        "status": 404
    }

# ======= Handle error 422 ===============
def _invalid_json(p_id=None, error=None):
    return {
        "message": "Permssion Created failed," if not p_id else "Permission Updated failed.",
        "error": error.messages if error else "Invalid JSON payload,",
        "status": 422
    }
#=========================================================================================================

@permission_bp.get("/")
def index():
    response = PermissionResponseSchema(many=True)
    permissions = PermissionService.get_all()

    if permissions is None:

        return jsonify(_file_not_found()), 404

    return jsonify(response.dump(permissions)), 200


@permission_bp.get("/<int:permission_id>")
def detail(permission_id: int):

    response = PermissionResponseSchema()
    permission = PermissionService.get_by_id(permission_id)

    if not permission:
        return jsonify(_file_not_found(permission_id)), 404

    return jsonify(response.dump(permission)), 200


@permission_bp.post("/create")
def create():
    
    try:
        schema = PermissionCreateSchema()

        data = schema.load(request.get_json())

        PermissionService.create(data=data)
        
        return jsonify({"message": "Permission created successfully."}), 201

    except ValidationError as error:
        return jsonify(_invalid_json(error=error)), 422

@permission_bp.put("/edit/<int:permission_id>")
def edit(permission_id: int):
    try:
        response = PermissionResponseSchema()
        schema = PermissionUpdateSchema(permission_id)
        data = schema.load(request.get_json())
        permission = PermissionService.get_by_id(permission_id)
        
        if not permission:
            return jsonify(_file_not_found(permission_id)), 404
        perm_res = PermissionService.update(permission=permission, data=data)
        return jsonify(response.dump(perm_res)), 200
    except ValidationError as error:
        return jsonify(_invalid_json(permission_id, error)), 422

@permission_bp.delete("/delete/<int:permission_id>")
def delete(permission_id: int):
    permission = PermissionService.get_by_id(permission_id)
    if not permission:
        return jsonify(_file_not_found(permission_id)), 404

    PermissionService.delete(permission)
    return jsonify({"message": "User deleted successfully."}), 200
