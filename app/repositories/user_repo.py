from ..models.user import User
from extensions import db
from sqlalchemy import func

def get_all_users():
    return User.query.all()

def get_user_by_id(user_id: int):
    return User.query.filter_by(id=user_id).first()

def get_user_by_username(username: str):
    return User.query.filter(func.lower(User.username)==username.lower()).first()

def get_user_by_email(email: str):
    return User.query.filter(func.lower(User.email)==email.lower()).first()

def add_user(user: User):
    db.session.add(user)
    db.session.commit()

    return user

def delete_user(user: User):
    db.session.delete(user)
    return

def get_updated_username(user_id: int, username: str):
    User.query.filter(
        User.id != user_id,
        func.lower(User.username) == username.lower()
    ).first()
