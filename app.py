# app.py - Ponto de entrada da aplicação Flask
# Aqui inicializamos o Flask, SQLAlchemy e registramos as rotas (blueprints)
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from config import Config
from models.user import db as user_db
from routes.auth_routes import auth_bp
from routes.product_routes import product_bp
from routes.order_routes import order_bp
from routes.payment_routes import payment_bp

# Inicializa a aplicação Flask
app = Flask(__name__)
# Carrega as configurações do projeto
app.config.from_object(Config)
# Inicializa o banco de dados
user_db.init_app(app)

# Registra os blueprints das rotas
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(product_bp, url_prefix='/api')
app.register_blueprint(order_bp, url_prefix='/api')
app.register_blueprint(payment_bp, url_prefix='/api')

# Rota principal
@app.route('/')
def index():
    # Renderiza um template HTML simples
    return render_template('index.html')

# Executa a aplicação
if __name__ == '__main__':
    app.run(debug=True)