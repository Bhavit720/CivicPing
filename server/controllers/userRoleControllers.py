from flask import Blueprint,request
from ..utils.responses import success_response
from ..ValidationSchema.validationSchema import UserRoleSchema
from ..middlewares.validationCheck import validationCheck
from ..services.userRoleService import UserRoleService
bpUserRoleMST = Blueprint("userRoleMST",__name__,url_prefix="/userRoleMST")

@bpUserRoleMST.post('/create')
@validationCheck(UserRoleSchema())
def user_role_mst_create():
    data  = request.get_json()
    result = UserRoleService().create(data)
    return success_response("Successful",result)