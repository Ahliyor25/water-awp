from .database import BaseModel
import peewee as pw
from .users import Users
import datetime

class Company(BaseModel):
    id = pw.AutoField()
    user = pw.ForeignKeyField(Users, backref="users", null=True)
    name = pw.CharField(unique=True)
    created_at = pw.DateTimeField(default=datetime.datetime.now)
    updated_at = pw.DateTimeField(default=datetime.datetime.now)
    
    
    def get_all_transactions(self):
        from models.account import Account
        from models.transaction import Transaction

        accounts = Account.select().where(Account.company_id == self.id)
        
        account_ids = [account.id for account in accounts]
        
        transactions = Transaction.select().where(
            (Transaction.from_account.in_(account_ids)) | 
            (Transaction.to_account.in_(account_ids))
        )
        
        return transactions

    def to_dict(self):
        from models.account import Account
        accounts = Account.select().where(Account.company_id == self.id)
        print(f"Found accounts: {[account.id for account in accounts]}")

        

        accounts_list = [account.to_dict() for account in accounts]
        
        total_balance = sum(account.balance for account in accounts)
    
        return {
            "id" : self.id,
            "user_id" : self.user,
            "name" : self.name,
            "created_at" : self.created_at.strftime('%Y-%m-%d'),
            "updated_at" : self.updated_at.strftime('%Y-%m-%d'),
            "accounts": accounts_list,  # Включаем список аккаунтов
            "total_balance": total_balance  # Включаем общий баланс
        }
