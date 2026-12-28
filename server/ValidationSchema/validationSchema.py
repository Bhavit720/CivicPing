from marshmallow import (
    RAISE,
    Schema,
    ValidationError,
    fields,
    post_load,
    pre_load,
    validate,
    validates,
    validates_schema,
)
import re
from ..utils.errorHelpers import field_errors


class EnvironmentSchema(Schema):
    SECRET_KEY = fields.String(required=True)
    DATABASE_URL = fields.String(required=True)
    JWT_SECRET_KEY = fields.String(required=True)
    DEBUG = fields.Boolean(load_default=False)


class SignupSchema(Schema):
    class Meta:
        unknown = RAISE

    name = fields.String(
        required=True,
        error_messages=field_errors("Name"),
        validate=validate.Length(min=1, max=100, error="Name must be 1-100 characters."),
    )
    email = fields.Email(
        required=True,
        error_messages={**field_errors("Email"), "invalid": "Enter a valid email address."},
        validate=validate.Length(max=255, error="Email is too long."),
    )
    password = fields.String(
        required=True,
        load_only=True,
        error_messages=field_errors("Password"),
        validate=validate.Length(min=8, max=128, error="Password must be 8-128 characters."),
    )
    confirm_password = fields.String(
        load_only=True,
        error_messages=field_errors("Confirm password"),
    )
    phone_number = fields.String(
        load_default=None,
        allow_none=True,
        validate=validate.Length(max=20, error="Phone number is too long."),
    )

    @pre_load
    def normalize(self, data, **kwargs):
        if not isinstance(data, dict):
            return data
        data = dict(data)
        for key in ("name", "email", "phone_number"):
            if isinstance(data.get(key), str):
                data[key] = data[key].strip()
        if isinstance(data.get("email"), str):
            data["email"] = data["email"].lower()
        return data

    @validates("password")
    def validate_password(self, value, **kwargs):
        if len(value.encode("utf-8")) > 72:
            raise ValidationError("Password is too long (max 72 bytes).")
        if value.isdigit() or value.isalpha():
            raise ValidationError("Password must mix letters and numbers.")

    @validates_schema
    def passwords_match(self, data, **kwargs):
        confirm = data.get("confirm_password")
        if confirm is not None and confirm != data["password"]:
            raise ValidationError("Passwords do not match.", field_name="confirm_password")

    @post_load
    def drop_confirm(self, data, **kwargs):
        data.pop("confirm_password", None)
        return data


class UserRoleSchema(Schema):
    class Meta:
        unknown = RAISE

    name = fields.String(
        required=True,
        error_messages=field_errors("Name"),
        validate=validate.Length(min=1, max=50, error="Name must be 1-50 characters."),
    )
    code = fields.String(
        required=True,
        error_messages=field_errors("Code"),
        validate=validate.Length(min=1, max=30, error="Code must be 1-30 characters."),
    )

    @pre_load
    def normalize(self, data, **kwargs):
        if not isinstance(data, dict):
            return data
        data = dict(data)
        for key in ("name", "code"):
            if isinstance(data.get(key), str):
                data[key] = data[key].strip()
        if isinstance(data.get("code"), str):
            data["code"] = data["code"].upper()
        return data

    @validates("code")
    def validate_code(self, value, **kwargs):
        if not re.fullmatch(r"[A-Z0-9_]*", value):
            raise ValidationError("Code may contain only letters, digits and underscores.")
