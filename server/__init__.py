from flask import Flask
from .envSettings import settings
from .controllers import authControllers,userRoleControllers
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
    app.register_blueprint(authControllers.bpAuth)
    app.register_blueprint(userRoleControllers.bpUserRoleMST)
    return app