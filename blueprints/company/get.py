from flask import request, jsonify
from models.company import  Company
import peewee as pw
from .module import bp

@bp.get("/get")
@bp.get("/get/")
def get_company():
    
    companies =  Company.select()
    
    resp = []
    
    for i in companies:
        resp.append(i.to_dict())

    return jsonify({
        "message" : "success",
        "payload" : resp
    })
    
@bp.get("/get/<int:company_id>")
def get_company_by_id(company_id):
    try:
        # Пытаемся найти компанию по ID
        company = Company.get(Company.id == company_id)
        
        # Преобразуем компанию в словарь
        company_data = company.to_dict()

        return jsonify({
            "message": "success",
            "payload": company_data
        })
    except Company.DoesNotExist:
        # Если компания не найдена, возвращаем ошибку
        return jsonify({
            "message": "error",
            "error": "Company not found"
        }), 404

