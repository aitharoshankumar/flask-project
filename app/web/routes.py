from flask import render_template
from . import web_bp

@web_bp.get("/")
def home():
    return render_template("index.html")

@web_bp.get("/login")
def login_page():
    return render_template("login.html")

@web_bp.get("/tasks")
def tasks_page():
    return render_template("tasks.html")