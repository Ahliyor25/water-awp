from flask import request, jsonify
from models.users import Users
from models.account import  Account
import peewee as pw
from .module import bp

@bp.route("/create", methods = ["POST"])
def create_account():

    _name = request.json.get("name", None)
    _balance = request.json.get("balance", 0)
    _company_id = request.json.get("company_id", None)
    _currency_id= request.json.get("currency_id", None)
    
    if _name is None:
        return jsonify({"error": "No name provided"}), 400
    
    if _company_id is None:
        return jsonify({"error": "No company_id provided"}), 400 
    
    if _currency_id is None:
        return jsonify({"error": "No currency_id provided"}), 400 

    account = Account.create(
        name = _name,
        balance = _balance,
        company_id = _company_id,
        currency_id = _currency_id
    )

    return jsonify({
        "message" : "success",
        # "payload" : account.id
    })

