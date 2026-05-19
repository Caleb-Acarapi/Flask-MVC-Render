from flask import Blueprint, flash, redirect, request, url_for

from models.paciente_model import Paciente
from views import paciente_view

paciente_bp = Blueprint("paciente", __name__, url_prefix="/pacientes")


@paciente_bp.route("/")
def index():
    pacientes = Paciente.get_all()
    return paciente_view.list(pacientes)


@paciente_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_str = request.form.get("edad", "").strip()
        direccion = request.form.get("direccion", "").strip()
        telefono = request.form.get("telefono", "").strip()

        if not all([nombre, edad_str, direccion, telefono]):
            flash("Todos los campos son obligatorios.", "error")
            return paciente_view.create()

        try:
            edad = int(edad_str)
            if edad < 0 or edad > 150:
                raise ValueError
        except ValueError:
            flash("La edad debe ser un número entre 0 y 150.", "error")
            return paciente_view.create()

        paciente = Paciente(nombre, edad, direccion, telefono)
        paciente.save()
        flash("Paciente registrado correctamente.", "success")
        return redirect(url_for("paciente.index"))

    return paciente_view.create()


@paciente_bp.route("/show/<int:id>")
def show(id):
    paciente = Paciente.get_by_id(id)
    consultas = sorted(paciente.consultas, key=lambda c: c.fecha, reverse=True)
    return paciente_view.show(paciente, consultas)


@paciente_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    paciente = Paciente.get_by_id(id)

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_str = request.form.get("edad", "").strip()
        direccion = request.form.get("direccion", "").strip()
        telefono = request.form.get("telefono", "").strip()

        if not all([nombre, edad_str, direccion, telefono]):
            flash("Todos los campos son obligatorios.", "error")
            return paciente_view.edit(paciente)

        try:
            edad = int(edad_str)
            if edad < 0 or edad > 150:
                raise ValueError
        except ValueError:
            flash("La edad debe ser un número entre 0 y 150.", "error")
            return paciente_view.edit(paciente)

        paciente.update(
            nombre=nombre, edad=edad, direccion=direccion, telefono=telefono
        )
        flash("Paciente actualizado correctamente.", "success")
        return redirect(url_for("paciente.index"))

    return paciente_view.edit(paciente)


@paciente_bp.route("/delete/<int:id>")
def delete(id):
    paciente = Paciente.get_by_id(id)
    if paciente.consultas:
        flash("No se puede eliminar: tiene consultas asociadas.", "error")
        return redirect(url_for("paciente.index"))

    paciente.delete()
    flash("Paciente eliminado correctamente.", "success")
    return redirect(url_for("paciente.index"))
