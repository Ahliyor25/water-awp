from flask import request, jsonify
from models.users import Users
from models.transaction import  Transaction
from models.account import Account

from .module import bp
from peewee import DoesNotExist

@bp.route('/create', methods=['POST'])
def create_transaction():
    data = request.json
    try:
        from_account = Account.get(Account.id == data.get('from_account')) if data.get('from_account') else None
        to_account = Account.get(Account.id == data.get('to_account')) if data.get('to_account') else None
        amount = data['amount']
        transaction_type = data['transaction_type']
        description = data.get('description', '')

        transaction = Transaction(
            from_account=from_account,
            to_account=to_account,
            amount=amount,
            transaction_type=transaction_type,
            description=description
        )
        transaction.save_transaction()
        return jsonify(transaction.to_dict()), 201
    except DoesNotExist:
        return jsonify({"error": "Account not found"}), 404
