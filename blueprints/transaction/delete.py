from flask import request, jsonify
from models.users import Users
from models.transaction import  Transaction
from models.account import Account
from datetime import datetime
from decimal import Decimal


from .module import bp
from peewee import DoesNotExist

@bp.route('/delete/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    try:
        # Получаем транзакцию по ID
        transaction = Transaction.get(Transaction.id == transaction_id)

        # Проверяем, что from_account и to_account существуют перед доступом к их балансу
        if transaction.from_account:
            # Преобразуем баланс отправителя в Decimal, если это необходимо
            if isinstance(transaction.from_account.balance, float):
                transaction.from_account.balance = Decimal(transaction.from_account.balance)
        if transaction.to_account:
            # Преобразуем баланс получателя в Decimal, если это необходимо
            if isinstance(transaction.to_account.balance, float):
                transaction.to_account.balance = Decimal(transaction.to_account.balance)

        # Обрабатываем откат баланса для перевода
        if transaction.transaction_type == 'transfer':
            if transaction.from_account:
                # Увеличиваем баланс отправителя
                transaction.from_account.balance += transaction.amount
                transaction.from_account.save()

            if transaction.to_account:
                # Уменьшаем баланс получателя
                transaction.to_account.balance -= transaction.amount
                transaction.to_account.save()

        elif transaction.transaction_type == 'income':
            # Откатываем доход (уменьшаем баланс получателя)
            if transaction.to_account:
                transaction.to_account.balance -= transaction.amount
                transaction.to_account.save()

        elif transaction.transaction_type == 'expense':
            # Откатываем расход (увеличиваем баланс отправителя)
            if transaction.from_account:
                transaction.from_account.balance += transaction.amount
                transaction.from_account.save()

        # Удаляем транзакцию из базы
        transaction.delete_instance()

        # Возвращаем успешный ответ
        return jsonify({"message": "Transaction deleted successfully"}), 200

    except Transaction.DoesNotExist:
        # Если транзакция не найдена, возвращаем ошибку
        return jsonify({"error": "Transaction not found"}), 404