from .module import bp
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from models.users import Users
import datetime
import peewee as pw

@bp.route("/verifyEmail", methods=["POST"])
def Verify():
    _email = request.json.get("email", -1)
    _code = request.json.get("code", -1)

    if _email == -1 or _code == -1:
        return jsonify({"error": "Invalid request"}), 400
    
    if len(_code) != 6:
        return jsonify({"error": "Invalid verification code"}), 400

    try:
        user = Users.get(Users.email == _email)
    except pw.DoesNotExist:
        return jsonify({"error": "User does not exist"}), 404

    if user.verified:
        return jsonify({"error": "User already verified"}), 400

    if not user.code_expired_at or user.code_expired_at < pw.datetime.datetime.now():
        return jsonify({"error": "Verification code expired"}), 401

    if _code != user.one_time_code:
        return jsonify({"error": "Incorrect verification code"}), 401

    user.verified = True
    user.one_time_code = None  
    user.code_expired_at = None 
    user.save()

    access_token = create_access_token(identity=_email)
    return jsonify({"access_token": access_token}), 200