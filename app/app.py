import time
from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crud import db_crea, db_inserisci_nuovo_utente
from scripts.validazioni import valida_registrazione
from scripts.sicurezza import crea_hash_password
from scripts.errors import ErroriRegistrazione as er

SECRET_KEY = Config().SECRET_KEY

TENTATIVI = 3
ATTESA = 3 # in secondi

lista_ip_client = {} # lista delle richieste ricevute

app = Flask(__name__)
app.config.from_object(Config)

def imposta_tentativi(ip_client):
    tentativi_max = TENTATIVI

    if ip_client not in lista_ip_client:
        lista_ip_client[ip_client] = 1
    else:
        lista_ip_client[ip_client] += 1

    tentativi_attuali = lista_ip_client[ip_client]

    msg_1 = f"Tentativi effettuati = {tentativi_attuali}"

    if tentativi_attuali < tentativi_max:
        flash(msg_1)
    else:
        flash(f"{msg_1} - Tentativi esauriti")
        lista_ip_client[ip_client] = 0

    return tentativi_attuali

def attesa():
    time.sleep(ATTESA)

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

        # TODO 5.2 validazione dati login - boh poi vedremo chissà
        
        dati_verificati_in_db = False

        if dati_verificati_in_db:
            return redirect(url_for("profilo")) 
        else:
            ip_client = request.remote_addr
            tentativi = imposta_tentativi(ip_client)

            if tentativi == TENTATIVI:
                attesa() # questo funziona, ma è agghiacciante!
                pass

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