from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crud import db_crea, db_inserisci_nuovo_utente
from scripts.validazioni import valida_registrazione
from scripts.errors import ErroriRegistrazione as e

SECRET_KEY = Config().SECRET_KEY

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/")
def index():
    return render_template("index.html") #, csrf_token=SECRET_KEY

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/registra", methods=["GET", "POST"])
def registra():

    errori = {}
    username = ""
    email = ""

    if request.method == "POST":

        username = request.form.get("username").strip()
        email = request.form.get("email").strip().lower()
        password = request.form.get("password")
        conferma_password = request.form.get("conferma_password")

        # passo il return della validazione in una variabile
        errori = valida_registrazione(
            username=username,
            email=email,
            password=password,
            conferma_password=conferma_password)

        # se questa variabile è vuota, non ci sono errori
        if not errori:

            # TODO password hashing
            db_inserisci_nuovo_utente(
                username,
                email,
                password,
                password_hash="")

            return redirect(url_for("login"))
        
    # passiamo gli errori nel render, così da poterli associare al value degli input del form
    return render_template(
        "registra.html",
        errori=errori,
        username=username,
        email=email)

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

    db_crea()
    app.run(debug=True)