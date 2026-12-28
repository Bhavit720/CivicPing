from flask import Blueprint

from ..middlewares.validationCheck import validationCheck
from ..utils.responses import success_response
from ..ValidationSchema.validationSchema import SignupSchema

bpAuth = Blueprint("auth", __name__, url_prefix="/userMST")


@bpAuth.post("/signup")
@validationCheck(SignupSchema())
#remaining to complete
def user_MST_Create(data):
    return success_response("Signup payload is valid.", status=200)
