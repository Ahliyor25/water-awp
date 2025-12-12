from flask import request, jsonify
from models.currency import  Currency
import peewee as pw
from .module import bp

@bp.get("/get")
def get_currency():
    
    curren =  Currency.select()
    
    resp = []
    
    resp = [i.to_dict() for i in curren]

    return jsonify({
        "message" : "success",
        "payload" : resp
    })

