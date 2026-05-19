from flask import Flask, redirect, request, session, url_for

from controllers.auth_controller import auth_bp
from controllers.consulta_controller import consulta_bp
from controllers.medico_controller import medico_bp
from controllers.paciente_controller import paciente_bp
from database import db
from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from views import main_view

app = Flask(__name__)

app.config["SECRET_KEY"] = "dev-clinica-tem742"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///clinica.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    import models  # noqa: F401

    db.create_all()

app.register_blueprint(auth_bp)
app.register_blueprint(medico_bp)
app.register_blueprint(paciente_bp)
app.register_blueprint(consulta_bp)


@app.before_request
def require_login():
    public = {"auth.login", "auth.register", "static"}
    if request.endpoint in public or request.endpoint is None:
        return None
    if "user_id" not in session:
        return redirect(url_for("auth.login"))


@app.route("/")
def home():
    stats = {
        "medicos": Medico.query.count(),
        "pacientes": Paciente.query.count(),
        "consultas": Consulta.query.count(),
    }
    return main_view.index(stats)


if __name__ == "__main__":
    app.run(debug=True)
