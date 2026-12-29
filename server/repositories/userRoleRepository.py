from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database.schema import UserRole


class UserRoleRepository:
    def __init__(self):
        self.user_role = UserRole

    def create(self, data: dict, db: Session) -> UserRole:
        user_role = self.user_role(**data)
        db.add(user_role)
        return user_role

    def get_by_id(self, id, db: Session) -> UserRole | None:
        return db.scalar(select(self.user_role).where(self.user_role.id == id))

    def find_by_code_first_one(self, code: str, db: Session) -> UserRole | None:
        return db.scalar(select(self.user_role).where(self.user_role.code == code))

    def find_by_name_first_one(self, name: str, db: Session) -> UserRole | None:
        return db.scalar(select(self.user_role).where(self.user_role.name == name))
