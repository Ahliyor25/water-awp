from .module import bp
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from models.users import Users
import peewee as pw

@bp.route("/login", methods = ["POST"])
def Login():
    _email = request.json.get("email", -1)
    _password = request.json.get("password", -1)

    if _email == -1 or _password == -1:
        return jsonify({"error": "No email or password provided"}), 400
    
    try:
        us = Users.get(Users.email == _email)
    except pw.DoesNotExist:
        return jsonify({"error": "User does not exist"}), 404
    
    if us.password != _password:
        return jsonify({"error": "Wrong password"}), 401


    access_token = create_access_token(identity=_email, additional_claims={
        "id": us.id,
        "email": us.email,
        "name" : "Demo Account",
        "role" : "user",
        "role_id" : 1,
        "dataset" : "bank",
        "initial_onboarding" : us.initial_onboarding
        
    })

    return jsonify({
        "access_token": access_token,
        "dataset" : "bank"
        })