from extensions import db
from ..models.role import Role

def get_all_roles():
    return Role.query.all()

def get_role_by_id(role_id: int):
    return Role.query.filter_by(id=role_id).first()

def app_role(role: Role):
    db.session.add(role)
    db.session.commit()

    return role

def delete_role(role: Role):
    db.session.delete(role)
