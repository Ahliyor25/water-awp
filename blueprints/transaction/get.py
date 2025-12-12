from flask import request, jsonify
from models.transaction import  Transaction
from models.company import Company
import peewee as pw
from .module import bp


@bp.get("/get")
def get_transactions():
    company_id = request.args.get('company_id')
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    transaction_type = request.args.get('transaction_type')
    
    
    print(transaction_type)

    
    if not company_id:
        return jsonify({"error": "company_id is required"}), 400

    try:
        
        company = Company.get(Company.id == company_id)
    except Company.DoesNotExist:
        return jsonify({"error": "Company not found"}), 404

   
    all_transactions = company.get_all_transactions()

    # Рассчитываем смещение и выбираем нужные транзакции
    offset = (page - 1) * limit
    paginated_transactions = all_transactions.limit(limit).offset(offset)

   
    total_transactions = all_transactions.count()

   
    total_pages = (total_transactions + limit - 1) // limit
    
   
    return jsonify({
        'transactions': [transaction.to_dict() for transaction in paginated_transactions],  
        'total_pages': total_pages,     
        'current_page': page,           
        'total_transactions': total_transactions
    })
    
@bp.get("/get/<int:transaction_id>")
def get_transaction_by_id(transaction_id):
    try:
    
        transaction = Transaction.get(Transaction.id == transaction_id)
        return jsonify({
            'transaction': transaction.to_dict()
        })
    except Transaction.DoesNotExist:
        return jsonify({'error': 'Transaction not found'}), 404
    
    

@bp.get("/get/search")
def search_transactions():
    # Получаем параметры для фильтрации
    company_id = request.args.get('company_id', None)
    transaction_type = request.args.get('transaction_type', None)

    # Проверяем, что transaction_type передан в запросе
    if not transaction_type:
        return jsonify({"error": "transaction_type is required"}), 400

    # Проверяем, что transaction_type является одним из допустимых значений
    if transaction_type not in ['income', 'expense', 'transfer']:
        return jsonify({"error": "Invalid transaction_type. Must be one of 'income', 'expense', or 'transfer'."}), 400

    # Проверяем, что company_id передан в запросе
    if not company_id:
        return jsonify({"error": "company_id is required"}), 400

    # Получаем компанию по ID
    try:
        company = Company.get(Company.id == company_id)
    except Company.DoesNotExist:
        return jsonify({"error": "Company not found"}), 404

    # Формируем запрос, фильтруя по типу транзакции и компании
    query = Transaction.select().where(
        (Transaction.transaction_type == transaction_type) &
        (Transaction.from_account == company) | (Transaction.to_account == company)
    )

    # Преобразуем результаты в список словарей
    transactions = [transaction.to_dict() for transaction in query]

    return jsonify(transactions), 200
    
