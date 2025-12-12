from flask import request, jsonify
from models.company import Company
import peewee as pw
from .module import bp

@bp.delete("/delete/<id>")
def delete_company(id):
    try:
        company = Company.get(Company.id == id)
        
        company.delete_instance()
        
        return jsonify({
            "message": "Company deleted successfully"
        })
    except Company.DoesNotExist:
        return jsonify({"message": "Company not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500