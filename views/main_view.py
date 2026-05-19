from flask import render_template


def index(stats):
    return render_template("home/index.html", stats=stats)
