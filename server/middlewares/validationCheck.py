from functools import wraps

from flask import request
from marshmallow import Schema, ValidationError

from ..utils.errorHelpers import format_validation_error
from ..utils.responses import error_response


def validationCheck(schema: Schema):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            payload = request.get_json(silent=True)
            if payload is None:
                return error_response("Request body must be valid JSON.", status=400)
            try:
                data = schema.load(payload)
            except ValidationError as err:
                return error_response(
                    "Validation failed.", format_validation_error(err), status=422
                )
            return func(*args, data=data, **kwargs)

        return wrapper

    return decorator
