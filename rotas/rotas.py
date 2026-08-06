from flask import Blueprint, render_template, session, redirect, url_for

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Se não estiver logado, manda para login
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    # Se estiver logado, manda para home
    return redirect(url_for('main.home'))

@main_bp.route('/home')
def home():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('home.html')

