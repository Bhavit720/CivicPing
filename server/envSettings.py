import os
from pathlib import Path
from marshmallow import ValidationError
from dotenv import load_dotenv
from .ValidationSchema.validationSchema import EnvironmentSchema


BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


def load_settings():
    env_data = {
        "SECRET_KEY": os.getenv("SECRET_KEY"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "JWT_SECRET_KEY": os.getenv("JWT_SECRET_KEY"),
        "DEBUG": os.getenv("DEBUG", "false"),
    }

    try:
        return EnvironmentSchema().load(env_data)

    except ValidationError as error:
        raise RuntimeError(
            f"Environment configuration error: {error.messages}"
        ) from error


settings = load_settings()