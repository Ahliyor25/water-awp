from .database import BaseModel
import peewee as pw

class Users(BaseModel):
    id = pw.AutoField()
    email = pw.CharField()
    one_time_code = pw.CharField(null=True)
    initial_onboarding = pw.BooleanField(default=False)
