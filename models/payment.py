db = SQLAlchemy()
# models/payment.py - Modelo de Pagamento
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Classe que representa o pagamento no banco de dados
class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)                # Identificador único
    order_id = db.Column(db.Integer, db.ForeignKey('order.id')) # ID do pedido relacionado
    amount = db.Column(db.Float, nullable=False)                # Valor do pagamento
    status = db.Column(db.String(50), default='pending')        # Status do pagamento
    # Adicione outros campos conforme necessário
