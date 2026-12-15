from marshmallow import ValidationError


def field_errors(label: str) -> dict:
    return {
        "required": f"{label} is required.",
        "null": f"{label} cannot be empty.",
        "invalid": f"{label} is not valid.",
    }


def flatten_errors(errors, prefix: str = "") -> dict[str, list[str]]:
    flat: dict[str, list[str]] = {}

    if isinstance(errors, dict):
        for key, value in errors.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            flat.update(flatten_errors(value, path))
    elif isinstance(errors, list):
        if all(isinstance(item, str) for item in errors):
            flat[prefix or "_schema"] = errors
        else:
            for index, item in enumerate(errors):
                flat.update(flatten_errors(item, f"{prefix}.{index}"))
    else:
        flat[prefix or "_schema"] = [str(errors)]

    return flat


def format_validation_error(err: ValidationError) -> dict[str, list[str]]:
    return flatten_errors(err.messages)
