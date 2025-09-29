# /models/user_model.py
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class Colaborador(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    funcao = db.Column(db.String(50), nullable=False, default='terapeuta')
    primeiro_login = db.Column(db.Boolean, default=True)

    # --- NOVOS CAMPOS ---
    telefone = db.Column(db.String(20), nullable=True)
    data_nascimento = db.Column(db.Date, nullable=True)
    biografia = db.Column(db.Text, nullable=True)
    especialidades = db.Column(db.Text, nullable=True)
    # --------------------

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

def get_user_by_id(user_id):
    return Colaborador.query.get(int(user_id))