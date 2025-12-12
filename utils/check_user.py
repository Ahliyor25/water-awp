from models.users import Users

def check_user():
    try:
        Users.get(Users.email == "guest@predictory.pro")
    except Users.DoesNotExist:
        Users.create(email="guest@predictory.pro", password="predictory2024", dataset="ooh")

