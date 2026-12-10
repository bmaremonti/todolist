from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crea_db import crea_db
from scripts.validazioni import (
    valida_email_registrazione,
    valida_password_registrazione,
    valida_username_registrazione
)

SECRET_KEY = Config().SECRET_KEY

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/")
def index():
    return render_template("index.html") #, csrf_token=SECRET_KEY

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/registra")
def registra():

    return render_template("registra.html")

@app.route("/registra_nuovo_utente", methods=["GET", "POST"])
def registra_nuovo_utente():

    if request.method == "POST":
        if valida_username_registrazione():
            if valida_email_registrazione():
                if valida_password_registrazione():
                    flash("Registrazione completata")
                    return redirect(url_for("login"))
                else:
                    flash("password non valida")
            else:
                flash("email non valida")
        else:
            flash("username non valido")

@app.route("/profilo")
def profilo():

    registrato = True # TODO placeholder
    loggato = True # TODO placeholder
    
    if registrato:
        if loggato:
            return render_template("profilo.html")
        else:
            return redirect(url_for("login"), code=200)
    else:
        return redirect(url_for("login"), code=200)

@app.route("/dashboard")
def dashboard():
    pass    


if __name__=="__main__":

    crea_db()
    app.run(debug=True)