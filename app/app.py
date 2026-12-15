from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crud import db_crea, db_inserisci_nuovo_utente
from scripts.validazioni import valida_registrazione
from scripts.sicurezza import crea_hash_password
from scripts.errors import ErroriRegistrazione as er

SECRET_KEY = Config().SECRET_KEY

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/")
def index():
    return render_template("index.html") #, csrf_token=SECRET_KEY

@app.route("/login", methods=["GET", "POST"])
def login():

    # 1 - INIT VARIABILI
    errori = {}
    username = ""
    email = ""
    password = ""
    
    if request.method == "POST":
        username = request.form.get("username").strip()
        email = request.form.get("email").strip().lower()
        password = request.form.get("password")
        conferma_password = request.form.get("conferma_password")

    return render_template(
        "login.html",
        errori=errori,
        username=username,
        email=email)

@app.route("/registra", methods=["GET", "POST"])
def registra():

    # 1 - INIT VARIABILI
    errori = {}
    username = ""
    email = ""

    # 2 - CHECK METODO DI RICHIESTA
    if request.method == "POST": 

        # 3 - LEGGO I DATI DAL FORM
        username = request.form.get("username").strip()
        email = request.form.get("email").strip().lower()
        password = request.form.get("password")
        conferma_password = request.form.get("conferma_password")

        # 4 - VALIDAZIONE I DATI INSERITI
        errori = valida_registrazione(
            username=username,
            email=email,
            password=password,
            conferma_password=conferma_password)
        
        # 5 - SE NON CI SONO ERRORI -> PROCEDO (il dict è vuoto)
        if not errori:
            
            password_hash = crea_hash_password(password)

            try:
                db_inserisci_nuovo_utente(username, email, password_hash)
            except:
                # TODO - 
                flash(er.ACCOUNT_ESISTENTE)
                return render_template(
                        "registra.html",
                        errori=errori,
                        username=username,
                        email=email)
            else:
                flash("Registrazione avvenuta con successo.")
                return redirect(url_for("login"))
        
    return render_template(
        "registra.html",
        errori=errori,
        username=username,
        email=email)

@app.route("/profilo")
def profilo():

    return render_template("profilo.html")

@app.route("/dashboard")
def dashboard():

    return render_template("admin-dashboard.html")

if __name__=="__main__":

    db_crea()
    app.run(debug=True)