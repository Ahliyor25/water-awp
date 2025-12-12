from flask import request, jsonify
from models.users import Users
from models.currency import  Currency
import peewee as pw
from .module import bp

@bp.route("/create", methods = ["POST"])
def create_currency():

    _name = request.json.get("name", None)
    _symbol = request.json.get("symbol", None)

    if _name is None:
        return jsonify({"error": "No name provided"}), 400
    

    company = Currency.create(
        name = _name,
        symbol = _symbol
        
    )

    return jsonify({
        "message" : "success",
        "payload" : company.id
    })

