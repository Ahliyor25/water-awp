from flask import request, jsonify
from models.account import  Account

import peewee as pw
from .module import bp

@bp.delete("/delete/<id>")
def delete_account(id):
    try:
        account = Account.get(Account.id == id)
        
        account.delete_instance()
        
        return jsonify({
            "message": "Account deleted successfully"
        })
    except Account.DoesNotExist:
        return jsonify({"message": "Account not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500