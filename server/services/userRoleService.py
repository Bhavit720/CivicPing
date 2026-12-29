from ..repositories import userRoleRepository
from database.schema import SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from ..utils.responses import error_response
class UserRoleService:
    def __init__(self,repository:userRoleRepository = userRoleRepository(),db:Session = SessionLocal()):
        self.db = db.begin()
        self.repo = repository

    def create(self,data:dict) ->dict:
        try:
            name = data.get("name")
            code = data.get("code")
            existing_name = self.repo.find_by_name_first_one(name,self.db)
            existing_code = self.repo.find_by_code_first_one(code,self.db)
            if existing_name or existing_code:
                return error_response("Duplicate Name or Code",None,409)
            data = self.repo.create(data,self.db)
            self.db.flush()
            return data
        except IntegrityError as error:
             error_response(error._message,None,409)
        

