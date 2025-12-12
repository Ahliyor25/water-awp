import peewee as pw
import peeweedbevolve
import os
from dotenv import load_dotenv

if ".env" in os.listdir():
    load_dotenv(".env")


db = pw.PostgresqlDatabase(
    os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host=os.getenv("POSTGRES_HOST"),
    port=5432,
)

class BaseModel(pw.Model):
    class Meta:
        database = db
    evolve = False
