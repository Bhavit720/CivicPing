from flask import Blueprint

from ..middlewares.validationCheck import validationCheck
from ..services.userRoleService import DuplicateUserRoleError, UserRoleService
from ..utils.responses import error_response, success_response
from ..ValidationSchema.validationSchema import UserRoleSchema

bpUserRoleMST = Blueprint("userRoleMST", __name__, url_prefix="/userRoleMST")


@bpUserRoleMST.post("/create")
@validationCheck(UserRoleSchema())
def user_role_mst_create(data):
    try:
        result = UserRoleService().create(data)
    except DuplicateUserRoleError as error:
        return error_response(str(error), status=409)
    return success_response("User role created.", result, status=201)
