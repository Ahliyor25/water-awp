from .database import BaseModel
import peewee as pw
import datetime
from .currency import Currency
from .company import Company
from .users import Users
import json



class Account(BaseModel):
    id = pw.AutoField()
    name  = pw.CharField()
    balance  = pw.FloatField(default=0)
    company_id = pw.ForeignKeyField(Company, backref="accounts")
    currency_id = pw.ForeignKeyField(Currency, backref='accounts')
    user_id = pw.ForeignKeyField(Users, backref='accounts', null=True)
    created_at = pw.DateTimeField(default=datetime.datetime.now)
    updated_at = pw.DateTimeField(default=datetime.datetime.now)

    def to_dict(self):
        return {
            "id" : self.id,
            "name" : self.name,
            "balance" : self.balance,
            "company_id": self.company_id.id if self.company_id else None,  # Extract the ID of the related Company
            "currency": self.currency_id.to_dict() if self.currency_id else None,  # Extract the related Currency as a dict
            "user_id": self.user_id.id if self.user_id else None,  # Extract the ID of the related User
            "created_at" : self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at" : self.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
