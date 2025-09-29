# /models/session_model.py
from app import db
from datetime import datetime

class Sessao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data_hora = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    status = db.Column(db.String(50), default='Agendada') # Ex: Agendada, Realizada, Cancelada

    # Esta é a "chave estrangeira" que conecta esta sessão a um cliente
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)

    def __repr__(self):
        return f'<Sessao {self.id} - {self.data_hora}>'