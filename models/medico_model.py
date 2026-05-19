from database import db


class Medico(db.Model):
    __tablename__ = "medicos"

    id_medico = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(80), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False)

    consultas = db.relationship("Consulta", back_populates="medico", lazy=True)

    def __init__(self, nombre, especialidad, telefono, correo):
        self.nombre = nombre
        self.especialidad = especialidad
        self.telefono = telefono
        self.correo = correo

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Medico.query.order_by(Medico.nombre).all()

    @staticmethod
    def get_by_id(id_medico):
        return Medico.query.get_or_404(id_medico)

    @staticmethod
    def get_by_correo(correo, exclude_id=None):
        query = Medico.query.filter_by(correo=correo)
        if exclude_id:
            query = query.filter(Medico.id_medico != exclude_id)
        return query.first()

    def update(self, nombre=None, especialidad=None, telefono=None, correo=None):
        if nombre:
            self.nombre = nombre
        if especialidad:
            self.especialidad = especialidad
        if telefono:
            self.telefono = telefono
        if correo:
            self.correo = correo
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
