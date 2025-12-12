from .module import bp
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from models.users import Users
from utils.sendSmtp import send_message
from utils.randomCode import randomCode
from datetime import *
import peewee as pw

@bp.route("/registration", methods = ["POST"])
def Registration():
    _email = request.json.get("email", -1)
    _password = request.json.get("password", -1)
    _name = request.json.get("name", "")
    _surname = request.json.get("surname", "")
    _company_name = request.json.get("company_name", "")

    if _email == -1 or _password == -1:
        return jsonify({"error": "No email or password provided"}), 400

    try:
        us = Users.get(Users.email == _email)

        if us.verified:
            return jsonify({"error": "User already verified"}), 400
        else:
            code = randomCode(5)
            us.one_time_code = code
            us.code_expired_at = pw.datetime.datetime.now() + pw.datetime.timedelta(minutes=15)
            us.name = _name
            us.surname = _surname
            us.company_name = _company_name
            us.save()
            send_message(code, _email)
            return jsonify({"message": "Verification code sent"}), 202
    except pw.DoesNotExist:
        pass
    
    code = randomCode(5)
    user = Users.create(email=_email, password=_password, one_time_code=code)
    user.code_expired_at = pw.datetime.datetime.now() + pw.datetime.timedelta(minutes=15)
    user.name = _name
    user.surname = _surname
    user.company_name = _company_name
    user.save()

    send_message(code, _email)

    return jsonify({"message": "Verification code sent"}), 202