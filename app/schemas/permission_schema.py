from marshmallow import fields, Schema, validate, validates, ValidationError, pre_load
from sqlalchemy import func
from ..models import Permission

class PermissionCreateSchema(Schema):

    code = fields.String(
        required=True,
        validate=validate.Length(min=3, max=60)
    )

    name = fields.String(
        required=True,
        validate=validate.Length(min=3, max=120)
    )

    module = fields.String(
        load_default="General",
    )

    description = fields.String(
        allow_none=True,
        validate=validate.Length(max=200)
    )

    @pre_load
    def normalize_data(self, data, **kwargs):
        if not isinstance(data, dict):
            return

        data = data.copy()

        if isinstance(data["name"], str):
            data["name"] = data.get("name", "").strip()

        if isinstance(data["code"], str):
            data["code"] = data.get("code", str).strip()

        if isinstance(data["module"], str):
            data["module"] = data.get("module", "").strip()

        return data

    @validates("code")
    def validate_code(self, value, **kwargs):
        if value is None:
            return

        value = value.strip()

        exist = Permission.query.filter(Permission.code == value).first()
        if exist:
            raise ValidationError("Selected code already exist.")
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)



class PermissionUpdateSchema(Schema):

    code = fields.String(
        allow_none=True,
        validate=validate.Length(min=3, max=70)
    )

    name = fields.String(
        allow_none=True,
        validate=validate.Length(min=3, max=120)
    )

    module = fields.String(
        allow_none=True
    )

    @pre_load
    def normalize_data(self, data, **kwargs):
        if not isinstance(data, dict):
            return

        data=data.copy()

        if isinstance(data["code"], str):
            data['code'] = data.get("code", "").strip()

        if isinstance(data["name"], str):
            data["name"] = data.get("name", "").strip()

        return data


    @validates("code")
    def validate_code(self, value, **kwargs):
        if value is None:
            return

        value = value.strip()

        exist = Permission.query.filter(
                                    Permission.id != self.permission_id,
                                    Permission.code == value
                                ).first()

        if exist:
            raise ValidationError("Selected permission already exist.")

    def __init__(self, permission_id=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.permission_id = permission_id


class PermissionResponseSchema(Schema):
    id = fields.Integer(dump_only=True)
    code = fields.String(dump_only=True)
    name = fields.String(dump_only=True)
    module = fields.String(dump_only=True)
    description = fields.String(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    roles = fields.Method("get_roles", dump_only=True)

    def get_roles(self, obj):
        return [role.name for role in obj.roles]