from .module import bp
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from models.users import Users
import peewee as pw


@bp.route("/confirmOtp", methods=["POST"])
def ConfirmOtp():
    _email = request.json.get("email", -1)
    _code = request.json.get("code", -1)


    if _email == -1 or _code == -1 :
        return jsonify({"error": "Incomplete data provided"}), 400




    try:
        user = Users.get(Users.email == _email, Users.one_time_code == _code)
    except pw.DoesNotExist:
        return jsonify({"error": "Invalid email or code"}), 400




    if user.code_expired_at < pw.datetime.datetime.now():
        return jsonify({"error": "Code expired"}), 400

    # Reset password

    user.save()

    return jsonify({"message": ""}), 200