from flask import request, jsonify
from models.currency import  Currency
import peewee as pw
from .module import bp
import datetime

@bp.put("/update/<id>")
def update_(id):
    try:

        currency = Currency.get(Currency.id == id)
        
        data = request.get_json()
        

        currency.name = data.get('name', Currency.name)
        currency.symbol = data.get('symbol', Currency.symbol) 

        currency.save()
        
        return jsonify({
            "message": "currency updated successfully",
            "payload": currency.to_dict()
        })
    except Currency.DoesNotExist:
        return jsonify({"message": "currency not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500
