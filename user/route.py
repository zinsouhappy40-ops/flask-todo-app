from flask import Blueprint, render_template, redirect, url_for

user_bp = Blueprint("user", __name__, template_folder="templates")

@user_bp.route("/user")
def acceuil():
    return render_template("acceuil.html")