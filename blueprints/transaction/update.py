from flask import request, jsonify
from models.users import Users
from models.transaction import Transaction
from models.account import Account
from datetime import datetime
from decimal import Decimal

from .module import bp
from peewee import DoesNotExist

@bp.route('/update/<int:transaction_id>', methods=['PUT'])
def update_transaction(transaction_id):
    data = request.json
    try:
        # Получаем существующую транзакцию
        transaction = Transaction.get(Transaction.id == transaction_id)
        
        # Сохраняем старые значения для отката
        old_values = {
            'from_account': transaction.from_account,
            'to_account': transaction.to_account,
            'amount': Decimal(transaction.amount),  # Приводим к Decimal
            'transaction_type': transaction.transaction_type
        }

        # Откатываем старые изменения баланса (как в delete)
        if old_values['transaction_type'] == 'transfer':
            if old_values['from_account']:
                old_values['from_account'].balance = Decimal(old_values['from_account'].balance) + old_values['amount']
                old_values['from_account'].save()
            if old_values['to_account']:
                old_values['to_account'].balance = Decimal(old_values['to_account'].balance) - old_values['amount']
                old_values['to_account'].save()
        elif old_values['transaction_type'] == 'income':
            if old_values['to_account']:
                old_values['to_account'].balance = Decimal(old_values['to_account'].balance) - old_values['amount']
                old_values['to_account'].save()
        elif old_values['transaction_type'] == 'expense':
            if old_values['from_account']:
                old_values['from_account'].balance = Decimal(old_values['from_account'].balance) + old_values['amount']
                old_values['from_account'].save()

        # Обновляем поля транзакции новыми данными
        transaction.from_account = Account.get(Account.id == data['from_account']) if data.get('from_account') else None
        transaction.to_account = Account.get(Account.id == data['to_account']) if data.get('to_account') else None
        transaction.amount = Decimal(data['amount'])  # Приводим к Decimal
        transaction.transaction_type = data['transaction_type']
        transaction.description = data.get('description', transaction.description)

        # Применяем новые изменения к балансам (как в create)
        if transaction.transaction_type == 'transfer':
            if transaction.from_account:
                transaction.from_account.balance = Decimal(transaction.from_account.balance) - transaction.amount
                transaction.from_account.save()
            if transaction.to_account:
                transaction.to_account.balance = Decimal(transaction.to_account.balance) + transaction.amount
                transaction.to_account.save()
        elif transaction.transaction_type == 'income':
            if transaction.to_account:
                transaction.to_account.balance = Decimal(transaction.to_account.balance) + transaction.amount
                transaction.to_account.save()
        elif transaction.transaction_type == 'expense':
            if transaction.from_account:
                transaction.from_account.balance = Decimal(transaction.from_account.balance) - transaction.amount
                transaction.from_account.save()

        # Сохраняем обновленную транзакцию
        transaction.save()

        return jsonify(transaction.to_dict()), 200

    except DoesNotExist as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400