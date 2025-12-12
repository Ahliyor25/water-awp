from flask import request, jsonify
from models.company import  Company
import peewee as pw
from .module import bp
import datetime

@bp.put("/update/<id>")
def update_company(id):
    try:
        # Получаем компанию по id
        company = Company.get(Company.id == id)
        
        # Получаем данные для обновления из запроса
        data = request.get_json()
        
        # Обновляем данные
        company.name = data.get('name', company.name)
        company.updated_at = datetime.datetime.now()  # обновляем время
        
        # Сохраняем изменения
        company.save()
        
        return jsonify({
            "message": "Company updated successfully",
            "payload": company.to_dict()
        })
    except Company.DoesNotExist:
        return jsonify({"message": "Company not found"}), 404
    except Exception as e:
        return jsonify({"message": "An error occurred", "error": str(e)}), 500
