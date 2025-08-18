db = SQLAlchemy()
# models/order.py - Modelo de Pedido
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Classe que representa o pedido no banco de dados
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)                # Identificador único
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))   # ID do usuário que fez o pedido
    total = db.Column(db.Float, nullable=False)                 # Valor total do pedido
    status = db.Column(db.String(50), default='pending')        # Status do pedido
    # Adicione outros campos conforme necessário
