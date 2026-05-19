from datetime import datetime

from flask import Blueprint, flash, redirect, request, url_for

from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from views import consulta_view

consulta_bp = Blueprint("consulta", __name__, url_prefix="/consultas")


@consulta_bp.route("/")
def index():
    desde = request.args.get("desde", "").strip()
    hasta = request.args.get("hasta", "").strip()
    fecha_desde = None
    fecha_hasta = None

    if desde:
        try:
            fecha_desde = datetime.strptime(desde, "%Y-%m-%d").date()
        except ValueError:
            flash("Fecha 'desde' inválida.", "error")

    if hasta:
        try:
            fecha_hasta = datetime.strptime(hasta, "%Y-%m-%d").date()
        except ValueError:
            flash("Fecha 'hasta' inválida.", "error")

    consultas = Consulta.get_all(desde=fecha_desde, hasta=fecha_hasta)
    return consulta_view.list(consultas, desde=desde, hasta=hasta)


@consulta_bp.route("/create", methods=["GET", "POST"])
def create():
    medicos = Medico.get_all()
    pacientes = Paciente.get_all()

    if not medicos or not pacientes:
        flash("Registra al menos un médico y un paciente primero.", "error")
        return redirect(url_for("home"))

    if request.method == "POST":
        fecha_str = request.form.get("fecha", "").strip()
        diagnostico = request.form.get("diagnostico", "").strip()
        tratamiento = request.form.get("tratamiento", "").strip()
        id_medico = request.form.get("id_medico", "").strip()
        id_paciente = request.form.get("id_paciente", "").strip()

        if not all([fecha_str, diagnostico, tratamiento, id_medico, id_paciente]):
            flash("Todos los campos son obligatorios.", "error")
            return consulta_view.create(medicos, pacientes)

        try:
            fecha = Consulta.parse_fecha(fecha_str)
        except ValueError:
            flash("Fecha inválida (use AAAA-MM-DD).", "error")
            return consulta_view.create(medicos, pacientes)

        consulta = Consulta(
            fecha, diagnostico, tratamiento, int(id_medico), int(id_paciente)
        )
        consulta.save()
        flash("Consulta registrada correctamente.", "success")
        return redirect(url_for("consulta.index"))

    return consulta_view.create(medicos, pacientes)


@consulta_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    consulta = Consulta.get_by_id(id)
    medicos = Medico.get_all()
    pacientes = Paciente.get_all()

    if request.method == "POST":
        fecha_str = request.form.get("fecha", "").strip()
        diagnostico = request.form.get("diagnostico", "").strip()
        tratamiento = request.form.get("tratamiento", "").strip()
        id_medico = request.form.get("id_medico", "").strip()
        id_paciente = request.form.get("id_paciente", "").strip()

        if not all([fecha_str, diagnostico, tratamiento, id_medico, id_paciente]):
            flash("Todos los campos son obligatorios.", "error")
            return consulta_view.edit(consulta, medicos, pacientes)

        try:
            fecha = Consulta.parse_fecha(fecha_str)
        except ValueError:
            flash("Fecha inválida (use AAAA-MM-DD).", "error")
            return consulta_view.edit(consulta, medicos, pacientes)

        consulta.update(
            fecha=fecha,
            diagnostico=diagnostico,
            tratamiento=tratamiento,
            id_medico=int(id_medico),
            id_paciente=int(id_paciente),
        )
        flash("Consulta actualizada correctamente.", "success")
        return redirect(url_for("consulta.index"))

    return consulta_view.edit(consulta, medicos, pacientes)


@consulta_bp.route("/delete/<int:id>")
def delete(id):
    consulta = Consulta.get_by_id(id)
    consulta.delete()
    flash("Consulta eliminada correctamente.", "success")
    return redirect(url_for("consulta.index"))
