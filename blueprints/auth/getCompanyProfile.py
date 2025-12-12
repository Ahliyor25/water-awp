from flask import jsonify, send_file,url_for
from .module import bp
import os

@bp.route('/vendor/profile', methods=['GET'])
def get_vendor_profile():
    try:
        name = os.getenv("company_name", "Unknown Company")
        logo_path = os.getenv("company_logo")
        
        resp = {
            "name": name,
            "logo_url": logo_path
        }
        return jsonify(resp), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    