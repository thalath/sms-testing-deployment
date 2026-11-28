from ..repositories.user_repo import get_all_users, get_user_by_id, add_user, delete_user
from ..repositories.role_repo import get_role_by_id
from ..models import User
from typing import List, Optional
from extensions import db

class UserService:

    @staticmethod
    def get_all() -> List[User]:
        return get_all_users()

    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        return get_user_by_id(user_id)

    @staticmethod
    def create(data: dict, role_id: Optional[int] = None,  password: Optional[str] = None) -> User:
        user = User(**data)
        if password:
            user.set_password(password)
        if role_id:
            role = get_role_by_id(role_id)
            if role:
                user.roles.append(role)
        add_user(user)
        return user

    @staticmethod
    def update(user: User, data: dict, role_id: Optional[int] = None, password: Optional[str] = None) -> User:
        
        for key, value in data.items():
            if value in data[key]:
                setattr(user, key, data[key])

        if password:
            user.set_password(password)

        if role_id:
            role = get_role_by_id(role_id)
            if role:
                user.roles = [role]
        db.session.commit()
        return user


    @staticmethod
    def delete(user: User) -> None:
        db.session.delete(user)
        db.session.commit()
