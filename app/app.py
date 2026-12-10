from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crea_db import crea_db
from scripts.validazioni import valida_registrazione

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
    """ legge i dati dal from apllicando uno .strip(),
    richiama le funzioni di validazione in fase di registrazione e
    restituisce il nuovo utente a validazione avvenuta"""

    # TODO capire dove/come/quando/perchè mettere messaggi di errore!

    # get dati dagli input del form di registrazione
    username = request.form.get("username").strip()
    email = request.form.get("email").strip().lower()
    password = request.form.get("password").strip()
    conferma_password = request.form.get("conferma_password").strip()

    # return render_template("prova.html", check="intanto vediamo se qua ci arrivo") # OK!!
    
    # aggiunta nuovo utente, se la validazione è passata
    if request.method == "POST":
        # return render_template("prova.html", check="intanto vediamo se qua ci arrivo") # OK!
        if valida_registrazione(
            username=username,
            email=email,
            password=password,
            conferma_password=conferma_password
        ):
            flash("Registrazione completata")
            return redirect(url_for("login"))
        
    flash("Dati inseriti non validi") # TODO delegare gli errori a chi di dovere e splittare i messaggi (solo in fase di registrazione!)
    return redirect(url_for("login"))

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