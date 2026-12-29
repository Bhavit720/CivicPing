from database.schema import UserRole

from sqlalchemy import select

class UserRoleRepository():
    def __init__(self):
        self.user_role = UserRole

    def create(self,data:dict,db) ->dict:
        user_role = self.userRole(**data)
        db.add(user_role)
        return user_role

    def get_by_id(self,id:int,db) ->dict[str,str]:
        return db.scalar(select(self.user_role).where(self.user_role.id == id))

    def find_by_code_first_one(self,code:str,db) ->dict[str,str]:
        return db.scalar(select(self.user_role).where(select.user_role.code == code)).first()

    def find_by_name_first_one(self,name:str,db) ->dict[str,str]:
        return db.scalar(select(self.user_role).where(self.user_role.name == name)).first()