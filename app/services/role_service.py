from typing import List, Optional
from extensions import db
from ..models import Permission, Role

class RoleService:

    @staticmethod
    def get_all() -> List[Role] :
        return Role.query.order_by(Role.id.desc()).all()

    @staticmethod
    def get_by_id(role_id: int) -> Optional[Role]:
        return db.session.get(Role, role_id)

    @staticmethod
    def create(data: dict, permission_ids: Optional[list[int]] = None) -> Role:
        
        # we set this without any validation because i have already validate it in schema
        role =Role(**data)

        if permission_ids:
            permissions = db.session.scalars(
                db.select(Permission).filter(
                    Permission.id.in_(permission_ids)
                )
            ).all()
            role.permissions = list(permission_ids)

        db.session.add(role)
        db.session.commit()
        return role

    @staticmethod
    def update(role: Role, data: dict, permission_ids: Optional[List[int]] = None) -> Role:

        for key, value in data.items():
            if key:
                setattr(role, key, value)

        perms: List[Permission] = []
        if permission_ids:
            perms = db.session.scalars(
                db.select(Permission).filter(
                    Permission.id.in_(permission_ids)
                )
            ).all()

        role.permissions = list(perms)
        
        db.session.commit()
        return role

    @staticmethod
    def delete(role: Role) -> None:
        db.session.delete(role)
        db.session.commit()
