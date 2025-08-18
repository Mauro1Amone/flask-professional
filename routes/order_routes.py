# routes/order_routes.py - Rotas de pedidos
from flask import Blueprint, jsonify

# Cria um blueprint para rotas de pedidos
order_bp = Blueprint('order', __name__)

# Rota para listar pedidos
@order_bp.route('/orders', methods=['GET'])
def list_orders():
    # Aqui você pode buscar pedidos do banco de dados
    pedidos = [
        {"id": 1, "usuario_id": 1, "total": 100.0, "status": "pago"},
        {"id": 2, "usuario_id": 2, "total": 50.0, "status": "pendente"}
    ]
    return jsonify(pedidos)
