from .users import Users
from .database import BaseModel
import peewee as pw

class Currency(BaseModel):
    id = pw.AutoField()
    name = pw.CharField(max_length=250, unique=True)
    symbol = pw.CharField(max_length=250 , null=True)
    
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "symbol": self.symbol
        }