# /routes/auth_routes.py
from flask import render_template, redirect, url_for, request, flash
from app import app, db
from models.user_model import Colaborador
from flask_login import login_user, logout_user, login_required, current_user

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = Colaborador.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            if user.primeiro_login:
                return redirect(url_for('primeiro_acesso'))
            return redirect(url_for('dashboard'))
        else:
            flash('Email ou senha inválidos.')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/primeiro-acesso', methods=['GET', 'POST'])
@login_required
def primeiro_acesso():
    if request.method == 'POST':
        nova_senha = request.form.get('nova_senha')
        confirm_senha = request.form.get('confirm_senha')
        if nova_senha == confirm_senha:
            current_user.set_password(nova_senha)
            current_user.primeiro_login = False
            db.session.commit()
            flash('Senha alterada com sucesso!')
            return redirect(url_for('dashboard'))
        else:
            flash('As senhas não coincidem.')
    return render_template('primeiro_acesso.html')