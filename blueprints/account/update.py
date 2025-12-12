from flask import request, jsonify
from models.account import  Account
import peewee as pw
from .module import bp
import datetime

@bp.put("/update/<id>")
def update_account(id):
    try:

        account = Account.get(Account.id == id)
        
        data = request.get_json()
    
        account.name = data.get('name', Account.name)
        account.balance = data.get('balance', Account.balance)
        account.company_id = data.get('company_id', Account.company_id)
        account.currency_id = data.get('currency_id', Account.currency_id)
        # account.user_id = data.get('user_id', Account.user_id)

        account.save()
        
        return jsonify({
            "message": "currency updated successfully",
            "payload": account.id
        })
    except Account.DoesNotExist:
        return jsonify({"message": "Account not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500
