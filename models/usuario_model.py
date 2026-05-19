from database import db
from werkzeug.security import check_password_hash, generate_password_hash


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), default="admin", nullable=False)

    def __init__(self, username, password, rol="admin"):
        self.username = username
        self.password_hash = generate_password_hash(password)
        self.rol = rol

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Usuario.query.all()

    @staticmethod
    def get_by_id(id_usuario):
        return Usuario.query.get(id_usuario)

    @staticmethod
    def get_by_username(username):
        return Usuario.query.filter_by(username=username).first()
