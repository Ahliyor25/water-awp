from flask import Flask, jsonify, send_file
from flask_cors import CORS
from blueprints.auth import bp as auth_bp
from blueprints.company.module import bp as company_bp
from blueprints.currency.module import bp as currency_bp
from blueprints.account.module import bp as account_bp
from blueprints.transaction.module import bp as transacion_bp
from datetime import timedelta
from flask_jwt_extended import JWTManager , jwt_required
from models.users import Users
import os
from models.database import db
from utils.check_user import check_user


app = Flask('water_awp')
app.register_blueprint(auth_bp)
app.register_blueprint(company_bp)
app.register_blueprint(currency_bp)
app.register_blueprint(account_bp)
app.register_blueprint(transacion_bp)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=48)

jwt = JWTManager(app)
CORS(app)


@app.route("/api/ping", methods=["GET"])
def Pong():
    return jsonify(message="Pong")    

if __name__ == "__main__":
    db.connect()
    db.evolve(interactive=False)
    check_user()
    app.run(host='0.0.0.0', port=13000)
