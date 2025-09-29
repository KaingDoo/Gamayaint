# /routes/main_routes.py

from flask import render_template, redirect, url_for, request, flash
from app import app, db
# Importa a classe Cliente e também as funções do session_model
from models.client_model import Cliente, get_all_clients, get_client_by_id, update_client_data, delete_client_by_id
from models.session_model import Sessao
from flask_login import login_required, current_user
from datetime import datetime
from models.session_model import Sessao

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    appointments_today = [
        {'time': '10:00', 'client': 'Maria Silva', 'therapy': 'Massoterapia'},
        {'time': '14:00', 'client': 'João Pereira', 'therapy': 'Reiki'}
    ]
    return render_template('dashboard.html', appointments=appointments_today)

# --- ROTAS DE CLIENTES ---

@app.route('/clientes')
@login_required
def listar_clientes():
    lista_de_clientes = get_all_clients()
    return render_template('clientes.html', clientes=lista_de_clientes)

@app.route('/cliente/<int:client_id>')
@login_required
def detalhe_cliente(client_id):
    cliente = get_client_by_id(client_id)
    return render_template('cliente_detalhe.html', cliente=cliente)

@app.route('/clientes/novo', methods=['GET'])
@login_required
def novo_cliente_form():
    return render_template('novo_cliente.html')

@app.route('/clientes/novo', methods=['POST'])
@login_required
def criar_novo_cliente():
    novo_cliente = Cliente(
        nome=request.form.get('nome'),
        email=request.form.get('email'),
        telefone=request.form.get('telefone'),
        terapia_principal=request.form.get('terapia_principal'),
        tipo_servico=request.form.get('tipo_servico'),
        preco=request.form.get('preco') or None
    )
    db.session.add(novo_cliente)
    db.session.commit()

    if novo_cliente.tipo_servico == 'Pacote':
        datas_horas = request.form.getlist('data_hora_sessao[]')
        for data_hora_str in datas_horas:
            if data_hora_str:
                data_hora_obj = datetime.strptime(data_hora_str, '%Y-%m-%dT%H:%M')
                nova_sessao = Sessao(data_hora=data_hora_obj, cliente_id=novo_cliente.id)
                db.session.add(nova_sessao)
    
    db.session.commit()
    return redirect(url_for('listar_clientes'))


@app.route('/cliente/editar/<int:client_id>', methods=['GET'])
@login_required
def editar_cliente_form(client_id):
    cliente = get_client_by_id(client_id)
    return render_template('editar_cliente.html', cliente=cliente)

@app.route('/cliente/editar/<int:client_id>', methods=['POST'])
@login_required
def salvar_edicao_cliente(client_id):
    dados_atualizados = {
        'nome': request.form.get('nome'),
        'email': request.form.get('email'),
        'telefone': request.form.get('telefone'),
        'terapia_principal': request.form.get('terapia_principal'),
        'tipo_servico': request.form.get('tipo_servico'),
        'preco': request.form.get('preco') or None
    }
    update_client_data(client_id, dados_atualizados)
    # Aqui também precisaremos adicionar a lógica para editar sessões no futuro
    return redirect(url_for('detalhe_cliente', client_id=client_id))

@app.route('/cliente/excluir/<int:client_id>', methods=['POST'])
@login_required
def excluir_cliente(client_id):
    delete_client_by_id(client_id)
    return redirect(url_for('listar_clientes'))

# --- ROTA DE PERFIL ---

@app.route('/perfil', methods=['GET', 'POST'])
@login_required
def perfil():
    if request.method == 'POST':
        current_user.nome = request.form.get('nome')
        current_user.email = request.form.get('email')
        current_user.telefone = request.form.get('telefone')
        current_user.biografia = request.form.get('biografia')
        current_user.especialidades = request.form.get('especialidades')
        
        data_nasc_str = request.form.get('data_nascimento')
        if data_nasc_str:
            current_user.data_nascimento = datetime.strptime(data_nasc_str, '%Y-%m-%d').date()
        else:
            current_user.data_nascimento = None

        nova_senha = request.form.get('nova_senha')
        if nova_senha:
            current_user.set_password(nova_senha)
        
        db.session.commit()
        flash('Seu perfil foi atualizado com sucesso!', 'success')
        return redirect(url_for('perfil'))

    return render_template('perfil.html')

    # Adicione esta rota em /routes/main_routes.py

@app.route('/sessao/mudar_status/<int:sessao_id>', methods=['POST'])
@login_required
def mudar_status_sessao(sessao_id):
    novo_status = request.form.get('novo_status')
    sessao = Sessao.query.get(sessao_id)

    if sessao:
        sessao.status = novo_status
        db.session.commit()
        flash(f'Status da sessão alterado para {novo_status}!', 'success')
    else:
        flash('Sessão não encontrada.', 'danger')

    # Redireciona de volta para a página do cliente a que a sessão pertence
    return redirect(url_for('detalhe_cliente', client_id=sessao.cliente_id))