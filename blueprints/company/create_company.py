from flask import request, jsonify
from models.users import Users
from models.company import  Company
import peewee as pw
from .module import bp

@bp.route("/create", methods = ["POST"])
def create_company():

    _name = request.json.get("name", None)

    if _name is None:
        return jsonify({"error": "No name provided"}), 400
    

    company = Company.create(
        name = _name
    )

    return jsonify({
        "message" : "success",
        "payload" : company.to_dict()
    })

