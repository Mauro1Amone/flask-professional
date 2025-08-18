db = SQLAlchemy()
# models/user.py - Modelo de Usuário
from flask_sqlalchemy import SQLAlchemy

# Instância do SQLAlchemy (compartilhada entre os modelos)
db = SQLAlchemy()

# Classe que representa o usuário no banco de dados
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Identificador único
    username = db.Column(db.String(80), unique=True, nullable=False)  # Nome de usuário
    email = db.Column(db.String(120), unique=True, nullable=False)    # Email do usuário
    password = db.Column(db.String(128), nullable=False)              # Senha (hash)
    # Adicione outros campos conforme necessário
