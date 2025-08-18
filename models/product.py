db = SQLAlchemy()
# models/product.py - Modelo de Produto
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Classe que representa o produto no banco de dados
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)         # Identificador único
    name = db.Column(db.String(100), nullable=False)     # Nome do produto
    price = db.Column(db.Float, nullable=False)          # Preço
    stock = db.Column(db.Integer, default=0)             # Estoque disponível
    # Adicione outros campos conforme necessário
