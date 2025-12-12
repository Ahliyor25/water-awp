from flask import request, jsonify
from models.currency import  Currency

import peewee as pw
from .module import bp

@bp.delete("/delete/<id>")
def delete_company(id):
    try:
        currencies = Currency.get(Currency.id == id)
        
        currencies.delete_instance()
        
        return jsonify({
            "message": "Currency deleted successfully"
        })
    except Currency.DoesNotExist:
        return jsonify({"message": "Currency not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500