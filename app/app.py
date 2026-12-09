import secrets
from flask import Flask, render_template

app = Flask(__name__)

TOKEN_VALIDO = secrets.token_hex(16)


@app.route("/")
def home():
    return render_template("index.html", csrf_token=TOKEN_VALIDO)


if __name__=="__main__":
    app.run(debug=True)