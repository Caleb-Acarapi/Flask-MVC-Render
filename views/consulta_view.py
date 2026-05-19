from flask import render_template


def list(consultas, desde="", hasta=""):
    return render_template(
        "consultas/index.html", consultas=consultas, desde=desde, hasta=hasta
    )


def create(medicos, pacientes):
    return render_template(
        "consultas/create.html", medicos=medicos, pacientes=pacientes
    )


def edit(consulta, medicos, pacientes):
    return render_template(
        "consultas/edit.html",
        consulta=consulta,
        medicos=medicos,
        pacientes=pacientes,
    )
