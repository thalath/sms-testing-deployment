from marshmallow import Schema, fields, validate, validates, pre_load, ValidationError
from ..models import Role
from sqlalchemy import func
from ..models import Permission
from extensions import db

class RoleCreateSchema(Schema):
    name = fields.String(
        required = True,
        validate=validate.Length(min=2, max=100),
    )

    description = fields.String(
        allow_none = True,
        validate=validate.Length(max=200)
    )

    permission_ids = fields.List(
        fields.Integer(),
        allow_none=True
    )

    @pre_load
    def normalize_data(self, data, **kwargs):
        if not isinstance(data, dict):
            return

        data = data.copy()
        if isinstance(data["name"], str):
            data["name"] = data.get("name", "").strip()

        return data

    @validates("name")
    def validate_name(self, value, **kwargs):
        if value is None:
            return

        value = value.strip()

        exist = Role.query.filter(func.lower(Role.name) == value.lower()).first()
        if exist:
            raise ValidationError("Selected name already exists.")

    @validates("permission_ids")
    def validate_permission_ids(self, value, **kwargs):
        if not isinstance(value, list):
            return

        exist = db.session.scalars(
            db.select(Permission).filter(Permission.id.in_(value))
        ).all()

        if not exist:
            raise ValidationError("Selected permission ids was not exist.")
        
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


class RoleUpdateSchema(Schema):
    
    name = fields.String(
        required=False,
        allow_none=True,
        validate=validate.Length(min=2, max=100)
    )

    description = fields.String(
        required=False,
        allow_none=True,
        validate=validate.Length(max=200)
    )

    permission_ids = fields.List(
        fields.Integer(),
        allow_none=True,
        required=False
    )

    @pre_load
    def normalize_data(self, data, **kwargs):
        if not isinstance(data, dict):
            raise ValidationError("data, must JSON payload.")

        data=data.copy()

        if data.get("name"):
            data["name"] = data.get("name", "").strip()

        return data

    @validates("name")
    def validate_name(self, value, **kwargs):

        if value is None:
            return
        value = value.strip()
        
        exist = Role.query.filter(
            Role.id != self.role_id,
            func.lower(Role.name) == value.lower()
        ).first()

        if exist:
            raise ValidationError(f"Selected name alread exist.{self.role_id}")

    @validates("permission_ids")
    def validate_permisison_ids(self, value, **kwargs):
        if value is None:
            return
        
        permission = db.session.scalars(
            db.select(Permission).filter(
                Permission.id.in_(value)
            )
        ).all()

        if not permission:
            raise ValidationError("Selected pemission does not exist.")

    def __init__(self, role_id=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.role_id = role_id

class RoleResponseSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)
    description = fields.String(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    users = fields.Method("get_users", dump_only=True)
    permissions = fields.Method("get_permissions", dump_only=True)
    
    def get_users(self, obj):
        return [user.username for user in obj.users]

    def get_permissions(self, obj):
        return [permission.code for permission in obj.permissions]
