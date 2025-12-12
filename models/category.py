from .database import BaseModel
import peewee as pw

class Category(BaseModel):
    id            = pw.AutoField()
    name          = pw.CharField()           
    type          = pw.CharField(choices=[  
        ('income',  'Доход'),
        ('expense', 'Расход')
    ], max_length=25)
    
    