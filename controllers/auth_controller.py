from flask import Blueprint, flash, redirect, request, session, url_for

from models.usuario_model import Usuario
from views import auth_view

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        confirm = request.form.get("confirm", "").strip()

        if not username or not password:
            flash("Usuario y contraseña son obligatorios.", "error")
            return auth_view.register()

        if password != confirm:
            flash("Las contraseñas no coinciden.", "error")
            return auth_view.register()

        if Usuario.get_by_username(username):
            flash("Ese usuario ya existe.", "error")
            return auth_view.register()

        usuario = Usuario(username, password)
        usuario.save()
        flash("Usuario registrado. Inicia sesión.", "success")
        return redirect(url_for("auth.login"))

    return auth_view.register()


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Usuario y contraseña son obligatorios.", "error")
            return auth_view.login()

        usuario = Usuario.get_by_username(username)
        if usuario and usuario.verify_password(password):
            session["user_id"] = usuario.id_usuario
            session["username"] = usuario.username
            flash(f"Bienvenido, {usuario.username}.", "success")
            return redirect(url_for("home"))

        flash("Credenciales incorrectas.", "error")

    return auth_view.login()


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("auth.login"))
