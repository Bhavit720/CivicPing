from flask import jsonify


def success_response(message: str = "OK", data=None, status: int = 200):
    return jsonify({"success": True, "message": message, "data": data}), status


def error_response(message: str, errors=None, status: int = 400):
    return jsonify({"success": False, "message": message, "data": errors}), status
