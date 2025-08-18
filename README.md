# Sistema de E-commerce com Flask

Este projeto é um exemplo de sistema de E-commerce desenvolvido em Flask, organizado de forma modular para facilitar manutenção, escalabilidade e integração com APIs de pagamento.

## Estrutura do Projeto

- `app.py`: Ponto de entrada da aplicação Flask.
- `config.py`: Configurações gerais do projeto.
- `models/`: Modelos de dados (ORM SQLAlchemy).
- `routes/`: Rotas/endpoints da aplicação.
- `services/`: Lógica de negócio e integrações externas.
- `utils/`: Funções utilitárias.
- `templates/` e `static/`: Para HTML, CSS, JS e imagens.

## Como rodar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute a aplicação:
   ```bash
   python app.py
   ```

Acesse em http://localhost:5000
