import sys
from flask import Flask, render_template, redirect, url_for
from pathlib import Path

# sto forzando il sys.path[0] a corrispondere alla root -> sys.path.insert(0, str(PROJECT_ROOT))
# non ho ancora capito qual è il modo migliore di gestire i moduli in un progetto con tante
# sottocartelle - questa è la soluzione che ho trovato al momento

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import Config
from scripts.crea_db import crea_db

SECRET_KEY = Config().SECRET_KEY

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", csrf_token=SECRET_KEY)

@app.route("/login")
def login():
    return render_template("login.html", csrf_token=SECRET_KEY)

@app.route("/registra")
def registra():

    registrato = True # TODO placeholder

    if registrato:
        return redirect(url_for("login"), code=200)
    else:
        return redirect(url_for("login"), code=200)
    return render_template("registra.html", csrf_token=SECRET_KEY)

@app.route("/profilo")
def profilo():

    registrato = True # TODO placeholder
    loggato = True # TODO placeholder
    
    if registrato:
        if loggato:
            return render_template(url_for("profilo"), csrf_token=SECRET_KEY)
        else:
            return redirect(url_for("login"), code=200)
    else:
        return redirect(url_for("login"), code=200)
    


if __name__=="__main__":

    crea_db()
    app.run(debug=True)