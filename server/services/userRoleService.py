from sqlalchemy.exc import IntegrityError

from ..database.schema import SessionLocal
from ..repositories.userRoleRepository import UserRoleRepository


class DuplicateUserRoleError(Exception):
    pass


class UserRoleService:
    def __init__(self, repository: UserRoleRepository | None = None, session_factory=SessionLocal):
        self.repo = repository or UserRoleRepository()
        self.session_factory = session_factory

    def create(self, data: dict) -> dict:
        with self.session_factory() as db:
            existing_name = self.repo.find_by_name_first_one(data["name"], db)
            existing_code = self.repo.find_by_code_first_one(data["code"], db)
            if existing_name or existing_code:
                raise DuplicateUserRoleError("Duplicate Name or Code")

            user_role = self.repo.create(data, db)
            try:
                db.commit()
            except IntegrityError as error:
                db.rollback()
                raise DuplicateUserRoleError("Duplicate Name or Code") from error

            return {
                "id": str(user_role.id),
                "name": user_role.name,
                "code": user_role.code,
                "is_active": user_role.is_active,
            }
