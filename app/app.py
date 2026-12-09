import secrets
from flask import Flask, render_template

app = Flask(__name__)

TOKEN_VALIDO = secrets.token_hex(16)


@app.route("/")
def home():
    return render_template("index.html", csrf_token=TOKEN_VALIDO)

@app.route("/login")
def login():
    return render_template("login.html", csrf_token=TOKEN_VALIDO)

@app.route("/registra")
def registra():
    return render_template("registra.html", csrf_token=TOKEN_VALIDO)

@app.route("/profilo")
def profilo():
    return render_template("profilo.html", csrf_token=TOKEN_VALIDO)

if __name__=="__main__":
    app.run(debug=True)