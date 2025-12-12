from .module import bp
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from models.users import Users
import peewee as pw
from utils.sendSmtp import send_message
from utils.randomCode import randomCode

@bp.route("/resetPassword", methods = ["POST"])
def ResetPassword():
    _email = request.json.get("email", -1)
    
    if _email == -1:
        return jsonify({"error": "No email provided"}), 400
    
    try:
        us = Users.get(Users.email == _email)
    except pw.DoesNotExist:
        return jsonify({"error": "User does not exist"}), 400
    
    # code = randomCode(5)

    # send_message(f"your code is {code}", _email)

    
    # us.one_time_code = code
    code = randomCode(5)
    us.one_time_code = code
    us.code_expired_at = pw.datetime.datetime.now() + pw.datetime.timedelta(minutes=15)
    us.save()

    send_message(code, _email)


    return jsonify({"message": "Code sent to your email"}), 200


@bp.route("/confirmPassword", methods=["POST"])
def ResetPasswordWithCode():
    _email = request.json.get("email", -1)
    _new_password = request.json.get("new_password", "")
    _code = request.json.get("code", -1)

    if _email == -1 or _new_password == "" or _code == -1:
        return jsonify({"error": "Incomplete data provided"}), 400

    try:
        user = Users.get(Users.email == _email)
    except pw.DoesNotExist:
        return jsonify({"error": "Invalid email or code"}), 400

    if user.code_expired_at < pw.datetime.datetime.now():
        return jsonify({"error": "Code expired"}), 400

    # Reset password
    user.password = _new_password

    if user.one_time_code == _code:
        user.one_time_code = None
        user.code_expired_at = None 
        user.save()
        return jsonify({"message": "Password reset successfully"}), 200
    else:
        return jsonify({"error": "invalid code"}), 400