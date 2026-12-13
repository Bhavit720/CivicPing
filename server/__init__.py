from flask import Flask
from envSettings import settings

def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE_URL=settings["DATABASE_URL"],
        SECRET_KEY=settings["SECRET_KEY"],
        WTF_CSRF_ENABLED=settings["WTF_CSRF_ENABLED"]
    )
    return app