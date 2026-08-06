from flask import Flask
from models.models import db
from rotas.auth import auth_bp
from rotas.rotas import main_bp

app = Flask(__name__)
app.secret_key = "chave_secreta_segura"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

print('./instance/database.db')

# registra os blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)

# cria as tabelas no banco
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
