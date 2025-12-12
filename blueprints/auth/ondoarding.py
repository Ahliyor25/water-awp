from .module import bp
from flask_jwt_extended import jwt_required, get_jwt
from models.users import Users
from flask import jsonify


@bp.route('/finishOnboarding', methods=['GET'])
@jwt_required()
def enable_initial_onboarding():
    try:
        user = Users.get(Users.id == get_jwt()["id"])

        if user.email == "guest@predictory.pro":
            user.initial_onboarding = False
        else:
            user.initial_onboarding = True
        
        user.save()
        return jsonify({"success": True, "message": "Success"}), 200
    
    except Users.DoesNotExist:
        return jsonify({"success": False, "message": "User not found."}), 404
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500