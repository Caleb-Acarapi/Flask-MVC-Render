from flask import Blueprint, flash, redirect, request, url_for

from models.medico_model import Medico
from views import medico_view

medico_bp = Blueprint("medico", __name__, url_prefix="/medicos")


@medico_bp.route("/")
def index():
    medicos = Medico.get_all()
    return medico_view.list(medicos)


@medico_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        especialidad = request.form.get("especialidad", "").strip()
        telefono = request.form.get("telefono", "").strip()
        correo = request.form.get("correo", "").strip()

        if not all([nombre, especialidad, telefono, correo]):
            flash("Todos los campos son obligatorios.", "error")
            return medico_view.create()

        if Medico.get_by_correo(correo):
            flash("Ya existe un médico con ese correo.", "error")
            return medico_view.create()

        medico = Medico(nombre, especialidad, telefono, correo)
        medico.save()
        flash("Médico registrado correctamente.", "success")
        return redirect(url_for("medico.index"))

    return medico_view.create()


@medico_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    medico = Medico.get_by_id(id)

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        especialidad = request.form.get("especialidad", "").strip()
        telefono = request.form.get("telefono", "").strip()
        correo = request.form.get("correo", "").strip()

        if not all([nombre, especialidad, telefono, correo]):
            flash("Todos los campos son obligatorios.", "error")
            return medico_view.edit(medico)

        if Medico.get_by_correo(correo, exclude_id=id):
            flash("Ya existe otro médico con ese correo.", "error")
            return medico_view.edit(medico)

        medico.update(
            nombre=nombre,
            especialidad=especialidad,
            telefono=telefono,
            correo=correo,
        )
        flash("Médico actualizado correctamente.", "success")
        return redirect(url_for("medico.index"))

    return medico_view.edit(medico)


@medico_bp.route("/delete/<int:id>")
def delete(id):
    medico = Medico.get_by_id(id)
    if medico.consultas:
        flash("No se puede eliminar: tiene consultas asociadas.", "error")
        return redirect(url_for("medico.index"))

    medico.delete()
    flash("Médico eliminado correctamente.", "success")
    return redirect(url_for("medico.index"))
