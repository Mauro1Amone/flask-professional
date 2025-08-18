auth_bp = Blueprint('auth', __name__)
# routes/auth_routes.py - Rotas de autenticação
from flask import Blueprint, request, jsonify

# Cria um blueprint para rotas de autenticação
auth_bp = Blueprint('auth', __name__)

# Rota para login de usuário
@auth_bp.route('/login', methods=['POST'])
def login():
    # Aqui você pode implementar a lógica de autenticação
    dados = request.get_json()
    usuario = dados.get('usuario')
    senha = dados.get('senha')
    # Exemplo de resposta
    return jsonify({"mensagem": f"Usuário {usuario} tentou logar."})
