from datetime import datetime

from extensions import db
from .associations import user_roles, role_permissions

class Role(db.Model):

    __tablename__ = "roles"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, index=True, nullable=False)
    description = db.Column(db.String(200))

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    users = db.relationship("User", secondary=user_roles, back_populates="roles")
    permissions = db.relationship("Permission", secondary=role_permissions, back_populates="roles")
    
    def has_permissions(self, permission_codes: str) -> bool:
        return any(
            p.code == permission_codes
            for p in self.permissions
        )

    def __repr__(self) -> str:
        return f"<Role {self.name}>"
