from marshmallow import Schema, fields

class EnvironmentSchema(Schema):
    SECRET_KEY = fields.String(required=True)
    DATABASE_URL = fields.String(required=True)
    JWT_SECRET_KEY = fields.String(required=True)
    DEBUG = fields.Boolean(load_default=False)
