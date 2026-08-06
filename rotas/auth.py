from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from models.models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        login = request.form['login']
        email = request.form['email']
        senha = request.form['senha']

        if User.query.filter_by(login=login).first():
            flash("Nome de usuário já existe!", "danger")
        elif User.query.filter_by(email=email).first():
            flash("Email já cadastrado!", "danger")
        else:
            hashed_pw = generate_password_hash(senha)
            new_user = User(login=login, email=email, senha=hashed_pw)
            db.session.add(new_user)
            db.session.commit()
            flash("Cadastro realizado com sucesso!", "success")
            return redirect(url_for('auth.login'))

    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login = request.form['login']
        senha = request.form['senha']

        user = User.query.filter_by(login=login).first()

        if user and check_password_hash(user.senha, senha):
            session['user_id'] = user.id
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for('main.home'))
        else:
            flash("Nome de usuário ou senha incorretos!", "danger")

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    flash("Logout realizado com sucesso!", "success")
    return redirect(url_for('auth.login'))
