from .database import BaseModel
import peewee as pw
from datetime import datetime
from .currency import Currency
from .company import Company
from .users import Users
from .account import Account
import json


class Transaction(BaseModel):
    from_account = pw.ForeignKeyField(Account, backref='outgoing_transactions', null=True, on_delete='SET NULL')  # Счет-отправитель
    to_account = pw.ForeignKeyField(Account, backref='incoming_transactions', null=True, on_delete='SET NULL')    # Счет-получатель
    amount = pw.DecimalField(max_digits=15, decimal_places=2)
    transaction_type = pw.CharField(choices=[('income', 'Income'), ('expense', 'Expense'), ('transfer', 'Transfer')], max_length=10)
    date = pw.DateTimeField(default=datetime.now)
    description = pw.TextField(null=True)
    created_at = pw.DateTimeField(default=datetime.now)
    updated_at = pw.DateTimeField(default=datetime.now)


    def save_transaction(self):
        # Если это перевод (transfer), нужно списать средства с одного счета и зачислить на другой
        # Если это перевод (transfer), нужно списать средства с одного счета и зачислить на другой
        if self.transaction_type == 'transfer' and self.from_account and self.to_account:
            self.from_account.balance -= self.amount
            self.from_account.save()

            self.to_account.balance += self.amount
            self.to_account.save()
        else:
        # Handle income or expense (non-transfer transactions)
            if self.transaction_type == 'income' and self.to_account:
                # Increase the balance for income
                self.to_account.balance += self.amount
                self.to_account.save()
            elif self.transaction_type == 'expense' and self.from_account:
            # Decrease the balance for expense
                    self.from_account.balance -= self.amount
                    self.from_account.save()

        super().save()

    def to_dict(self):
        return {
            "id" : self.id,
            "from_account": self.from_account.to_dict() if self.from_account else None,  # Use to_dict for related Account
            "to_account": self.to_account.to_dict() if self.to_account else None,        # Use to_dict for related Account
            "amount": abs(self.amount),
            "transaction_type": self.transaction_type,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S"),
            "description": self.description,
            "created_at" : self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at" : self.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
