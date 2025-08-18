# routes/product_routes.py - Rotas de produtos
from flask import Blueprint, jsonify

# Cria um blueprint para rotas de produtos
product_bp = Blueprint('product', __name__)

# Rota para listar produtos
@product_bp.route('/products', methods=['GET'])
def list_products():
    # Aqui você pode buscar produtos do banco de dados
    produtos = [
        {"id": 1, "nome": "Produto A", "preco": 10.0},
        {"id": 2, "nome": "Produto B", "preco": 20.0}
    ]
    return jsonify(produtos)
