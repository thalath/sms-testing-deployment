from extensions import db
from ..models import Permission


class PermissionService:

    @staticmethod
    def get_all() -> List[Permission]:
        return Permission.query.order_by(Permission.id.desc()).all()

    @staticmethod
    def get_by_id(permission_id: int) -> Optional[Permission]:
        return db.session.get(Permission, permission_id)


    @staticmethod
    def create(data: dict) ->Permission:

        permission = Permission(**data)
        if data["module"]:
            permission.module = data.get("module", "General").strip()

        db.session.add(permission)
        db.session.commit()
        return permission
    
    @staticmethod
    def update(permission: Permission, data: dict) -> Permission:

        for key, value in data.items():
            if key:
                setattr(permission, key, value)

        db.session.commit()
        return permission

    def delete(permission: Permission) -> None:
        db.session.delete(permission)
        db.session.commit()

