from flask import Blueprint, render_template, request, redirect, url_for, session
from models.user_model import get_user_by_username

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = get_user_by_username(username)

        if user and user["password"] == password:
          session["user_id"] = user["id"]
          session["role"] = user["role"]
          session["username"] = user["username"]
      
          if user["role"] == "admin":
              return redirect(url_for("admin.admin_dashboard"))
          else:
           return redirect(url_for("mechanic.mechanic_dashboard"))


        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@auth_bp.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    return "<h1>Dashboard - Logged in</h1>"


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
