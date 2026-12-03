from flask import Flask, render_template

app = Flask(__name__)

@app.route("/prova")
def test():

    #qui faccio tutti i miei bei calcoli

    return render_template("index.html", nome="bruno")

if __name__=="__main__":
    app.run(debug=True)
