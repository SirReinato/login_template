from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # chave primária
    login = db.Column(db.String(80), unique=True, nullable=False)  # nome de usuário único
    email = db.Column(db.String(120), unique=True, nullable=False)    # email único
    senha = db.Column(db.String(200), nullable=False)              # senha (armazenada com hash)
