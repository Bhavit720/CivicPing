from flask import Flask
from .envSettings import settings

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE_URL=settings["DATABASE_URL"],
        SECRET_KEY=settings["SECRET_KEY"],
        JWT_SECRET_KEY=settings["JWT_SECRET_KEY"],
        DEBUG=settings["DEBUG"],
    )
    if test_config:
        app.config.update(test_config)
    return app