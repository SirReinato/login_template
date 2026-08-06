# LOGIN_TEMPLATE

> Projeto base de autenticação com Flask, utilizando Blueprints, SQLAlchemy e Bootstrap. Serve como boilerplate para qualquer aplicação que precise de login, cadastro e proteção de rotas.

## Estrutura do Projeto

```
login_template/
│── app.py
│── models/
│   └── models.py
│── rotas/
│   ├── auth.py
│   └── rotas.py
│── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   └── register.html
│── static/
│── instance/
│   └── database.db
│── venv/
│── requirements.txt
│── README.md

```

## Funcionalidades

Cadastro de usuário com validação.

Login com senha criptografada.

Logout com limpeza de sessão.

Proteção de rotas (somente acessa /home se logado).

Estrutura modular com Blueprints.

Templates estilizados com Bootstrap.

## Fluxo de Navegação

Acesse / → redireciona para login.

Se não tiver conta, vá para /register → cria usuário.

Faça login em /login.

Após login, redireciona para /home.

Clique em Logout para sair da sessão.

## Dependências

Flask

Flask-SQLAlchemy

Werkzeug

Bootstrap (via CDN)

## Observações

O banco de dados padrão é SQLite (instance/database.db).

Para produção, configure outro banco em app.config['SQLALCHEMY_DATABASE_URI'].

O secret_key deve ser alterado para uma chave segura em produção.
