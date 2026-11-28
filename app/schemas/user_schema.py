import re
from marshmallow import Schema, fields, validate, validates, pre_load, validates_schema, ValidationError
from ..repositories.user_repo import get_user_by_username, get_user_by_email, get_updated_username
from ..models import Role

def strong_password(value):
    password = value or ""

    if len(password) < 8:
        raise ValidationError("Password must be at leat 8 characters.")

    if not re.search(r"[0-9]", password):
        raise ValidationError("Password must be contain at least one digit.")

    if not re.search(r"[a-z]", password):
        raise ValidationError("Password must contain at least one lowercase character.")

    if not re.search(r"[A-Z]", password):
        raise ValidationError("Password must be contain at least one uppercase character.")

    if not re.search(r"[^a-zA-Z0-9\s]", password):
        raise ValidationError("Password must be contain at least one special character.")

class UserCreateSchema(Schema):

    username = fields.String(
        required=True,
        validate=validate.Length(min=3, max=100)
    )

    full_name = fields.String(
        required=True,
        validate=validate.Length(min=3, max=120),
    )

    email = fields.Email(
        required=True,
        validate=validate.Length(max=150)
    )

    is_active = fields.Boolean(
        load_default=True,
    )

    is_verified = fields.Boolean(
        load_default=False,
    )

    password = fields.String(
        required=True,
        load_only=True,
        validate=[strong_password]
    )

    confirmation_password = fields.String(
        required=True,
        load_only=True,
        validate=[strong_password]
    )

    role_id = fields.Integer(
        required=False,
        allow_none=True
    )
   

    @validates("username")
    def validate_username(self, value, **kwargs):
        if value is None:
            return

        value = value.strip()
        exist = get_user_by_username(value)
        if exist:
            raise ValidationError("Username is already taken.")

    @validates("email")
    def validate_email(self, value, **kwargs):
        if value is None:
            return
        value = value.strip()

        exist = get_user_by_email(value)
        if exist:
            raise ValidationError("Email is already registered.")
    
    @validates_schema
    def validate_confirmation_password(self, data, **kwargs):
        if not isinstance(data, dict):
            return

        if data["confirmation_password"] != data["password"]:
            raise ValidationError({
                "confirmation_password": ["Password must be matched."]
            })
    @validates("role_id")
    def validate_role_id(self, value, **kwargs):
        if value is None:
            return
        role = db.session.scalars(
            db.select(Role).filter(Role.id.in_(vale))
        ).all()

        if not role:
            raise ValidationError("Selected role does not exist.")

class UserUpdateSchema(Schema):
    
    def __init__(self, user_id = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user_id = user_id
    
    username = fields.String(
        required=False,
        allow_none=True,
        validate=validate.Length(min=2, max=100)
    )

    full_name = fields.String(
        allow_none=True,
        validate=validate.Length(min=2, max=120)
    )

    role_id = fields.Integer(
        allow_none=True,
    )

    @validates("role_id")
    def validate_role_id(self, value, **kwargs):
        if value is None:
            return

        role = Role.query.filter_by(id=value).first()
        if not role:
            raise ValidationError("Selected role was not exist.")

    @validates("username")
    def validate_username(self, value, **kwargs):
        if value is None:
            return

        exist = get_updated_username(self.user_id, value)
        if exist:
            raise ValidationError("Username is already taken.")

class UserResponseSchema(Schema):
    id = fields.Integer(dump_only=True)
    username = fields.String(dump_only=True)
    full_name = fields.String(dump_only=True)
    is_active = fields.Boolean(dump_only=True)
    is_verified = fields.Boolean(dump_only=True)
    email = fields.Email(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    roles = fields.Method("get_roles", dump_only=True)

    def get_roles(self, obj):
         return [role.name for role in obj.roles]
