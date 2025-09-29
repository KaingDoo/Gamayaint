# /models/client_model.py
from app import db

class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True)
    telefone = db.Column(db.String(20))
    terapia_principal = db.Column(db.String(50))
    tipo_servico = db.Column(db.String(20), default='Individual')
    preco = db.Column(db.Float, nullable=True)

    # Relacionamento com a tabela de Sessões
    sessions = db.relationship('Sessao', backref='cliente', lazy=True, cascade="all, delete-orphan")

def get_all_clients():
    return Cliente.query.all()

def get_client_by_id(client_id):
    return Cliente.query.get(client_id)

def add_new_client(client_data):
    novo_cliente = Cliente(
        nome=client_data['nome'],
        email=client_data['email'],
        telefone=client_data['telefone'],
        terapia_principal=client_data['terapia_principal'],
        tipo_servico=client_data['tipo_servico'],
        preco=client_data['preco']
    )
    db.session.add(novo_cliente)
    db.session.commit()
    return novo_cliente # Retorna o objeto criado para podermos usar o ID

def update_client_data(client_id, data_to_update):
    cliente = Cliente.query.get(client_id)
    if cliente:
        cliente.nome = data_to_update['nome']
        cliente.email = data_to_update['email']
        cliente.telefone = data_to_update['telefone']
        cliente.terapia_principal = data_to_update['terapia_principal']
        cliente.tipo_servico = data_to_update['tipo_servico']
        cliente.preco = data_to_update['preco']
        db.session.commit()

def delete_client_by_id(client_id):
    cliente = Cliente.query.get(client_id)
    if cliente:
        db.session.delete(cliente)
        db.session.commit()