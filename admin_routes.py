# /routes/admin_routes.py
from flask import render_template, redirect, url_for, request, flash
from app import app, db
from models.user_model import Colaborador
from flask_login import login_required, current_user
from functools import wraps # Importação que estava faltando

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.funcao != 'admin':
            flash('Acesso não autorizado.')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/admin/colaboradores', methods=['GET', 'POST'])
@login_required
# @admin_required # Descomente quando quiser restringir apenas para admins
def gerenciar_colaboradores():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        funcao = request.form.get('funcao')
        senha_primaria = 'mudar123'

        novo_colaborador = Colaborador(nome=nome, email=email, funcao=funcao, primeiro_login=True)
        novo_colaborador.set_password(senha_primaria)
        db.session.add(novo_colaborador)
        db.session.commit()
        flash('Novo colaborador adicionado com sucesso!')
        return redirect(url_for('gerenciar_colaboradores'))

    colaboradores = Colaborador.query.all()
    # Este template ainda não foi criado, é um próximo passo
    return render_template('admin/colaboradores.html', colaboradores=colaboradores)