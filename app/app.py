from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from scripts.crud import db_crea, db_inserisci_nuovo_utente
from scripts.validazioni import valida_registrazione, valida_esiste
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

            # TODO password hashing

            # 6 - CHECK ESISTENZA USER|EMAIL NEL DB. SE ESISTE, STOPPA QUESTA FUNZIONE
            errori_esiste = valida_esiste(username, email)
            if errori_esiste:

                # 7 - AGGIORNO GLI ERRORI DIVISI PER USERNAME E EMAIL
                # VERIFICHIAMO ANCHE SE LA CHIAVE ESISTE ALTRIMENTI UN BEL KEY ERROR!
                if ("username" in errori_esiste) and (errori_esiste["username"]):
                    errori["username"] = errori_esiste["username"]
                if ("email" in errori_esiste) and (errori_esiste["email"]):
                    errori["email"] = errori_esiste["email"]

                return render_template(
                        "registra.html",
                        errori=errori,
                        username=username,
                        email=email)

            # 8 - INSERISCO IL NUOVO UTENTE NEL DB
            try:
                db_inserisci_nuovo_utente(
                    username,
                    email,
                    password_hash="prova")
            except:
                flash("errore qualsiasi")

            # 9 - REDIRECT ALLA PAGINA DI LOGIN
            return redirect(url_for("login"))
        
    # 10 - RENDER PAGINA DI REGISTRAZIONE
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