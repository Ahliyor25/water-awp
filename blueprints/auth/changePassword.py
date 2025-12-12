from .module import bp
from flask import request, jsonify
from models.users import Users
import peewee as pw

@bp.route("/changePassword", methods = ["POST"])
def ChangePassword():
    _email = request.json.get("email", -1)
    _password = request.json.get("password", -1)
    _code = request.json.get("code", -1)

    if _email == -1 or _password == -1 or _code == -1:
        return jsonify({"error": "No email or password or code provided"}), 400
    
    try:
        us = Users.get(Users.email == _email)
    except pw.DoesNotExist:
        return jsonify({"error": "User does not exist"}), 404
    
    if us.one_time_code != _code:
        return jsonify({"error": "Wrong code"}), 400
    
    if us.code_expired_at < pw.datetime.datetime.now():
        return jsonify({"error": "Code expired"}), 400
    
    us.password = _password
    us.one_time_code = None
    us.code_expired_at = None

    us.save()

    return jsonify({"message": "Password changed"}), 200