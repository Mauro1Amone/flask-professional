# Configurações gerais do projeto
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'sua_chave_secreta')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///ecommerce.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Configuração para API de pagamentos
    PAYMENT_API_KEY = os.environ.get('PAYMENT_API_KEY', 'sua_api_key')
