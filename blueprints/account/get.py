from flask import request, jsonify
from models.account import  Account
import peewee as pw
from .module import bp

@bp.get("/get")
def get_account():
    
    accounts =  Account.select()
    
    resp = []
    
    resp = [i.to_dict() for i in accounts]

    return jsonify({
        "message" : "success",
        "payload" : resp
    })

