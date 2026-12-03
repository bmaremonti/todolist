# ESERCIZI 1 -2 =======================================================
def es12():
    pass
    # File di partenza: app.py
    # from flask import Flask, request

    # app = Flask(__name__)


    # @app.route("/")
    # def index():
    #     return "<h1>Todo List</h1>"


    # @app.route("/task/<int:id>")
    # def task(id):
    #     return f"<h1>Task #{id}</h1><p>Tipo di id: {type(id).__name__}</p>"

    # @app.route("/about")
    # def about():
    #     return "<h1>about</h1>"

    # @app.route("/utente/<nome>")
    # def utente():
    #     return "<h1>utente</h1>"

    # ES 1
    # GET /task/3 - printerà correttamente
    # GET /task/abc - 404
    # GET /task/-5 - 404
    # POST / <!doctype html>
    # <html lang=en>
    # <title>405 Method Not Allowed</title>
    # <h1>Method Not Allowed</h1>
    # <p>The method is not allowed for the requested URL.</p>

    #ES2 
    # about     GET      /about - la richiesta eseguirà la def about
    # index     GET      /      - la richiesta eseguirà la def index       
    # static    GET      /static/<path:filename> forse il path dell'app.py?!!? - SBAGLIATO era la root di flask dove andrà a cercare tutta la roba
    # task      GET      /task/<int:id>  - la richiesta eseguirà la def task   
    # utente    GET      /utente/<nome>  - la richiesta eseguirà la def utente
    #3 - con /about
    # C:\Users\bruno>curl -i localhost:5000/about
    # HTTP/1.1 200 OK
    # Server: Werkzeug/3.1.9 Python/3.15.2
    # Date: Thu, 03 Dec 2026 14:22:39 GMT
    # Content-Type: text/html; charset=utf-8
    # Content-Length: 14
    # Connection: close

    # <h1>about</h1>
    # senza about - 
    # C:\Users\bruno>curl -i localhost:5000/about/
    # HTTP/1.1 404 NOT FOUND
    # Server: Werkzeug/3.1.9 Python/3.15.2
    # Date: Thu, 03 Dec 2026 14:23:36 GMT
    # Content-Type: text/html; charset=utf-8
    # Content-Length: 207
    # Connection: close

    # <!doctype html>
    # <html lang=en>
    # <title>404 Not Found</title>
    # <h1>Not Found</h1>
    # <p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>






# ESERCIZI 3 =======================================================
def es3():
    pass
    # from flask import Flask, redirect, url_for

    # app = Flask(__name__)

    # TASKS = {
    #     1: "Comprare il latte",
    #     2: "Studiare url_for e redirect",
    #     3: "Provare flask routes",
    # }


    # @app.route("/tasks/")
    # def lista_tasks():
    #     return "<h1>Elenco dei task</h1>"

    # # Aggiungi una route /vecchia-lista che reindirizzi permanentemente (301) verso lista_tasks usando redirect(...) 
    # # e url_for(...) (senza scrivere "/tasks/" a mano).

    # @app.route("/vecchia-lista/")
    # def lista_vecchia():
    #     return redirect(url_for("lista_tasks"), code=301)


# ESERCIZI 4 =======================================================

# File di partenza con problemi da risolvere: app.py
from flask import Flask, redirect, url_for, abort

app = Flask(__name__)

TASKS = {
    1: "Fare la spesa",
    2: "Leggere la documentazione Flask",
    3: "Esercitarsi con curl",
}


@app.route("/")
def index():
    # Problema 1: URL scritti a mano (hard-coded) nei link

    url_tasks_prima_pagina = redirect(url_for("tasks_prima_pagina"))

    return (
        f"""<h1>Todo List</h1>"
        '<a href="/{url_tasks_prima_pagina}">Vedi tutti i task</a> | '
        '<a href="/{url_tasks_prima_pagina}/1">Apri task #1</a>'"""
    )

# Problema 2: due route separate con logica quasi identica invece di defaults
# Unifica tasks_prima_pagina e tasks_pagina in una sola view function con due 
# decoratori @app.route(...) e defaults={"pagina": 1}.

@app.route("/tasks/pagina/<int:id>")
@app.route("/tasks/<int:id>")
def tasks_prima_pagina(id):
    return f"<h1>Elenco task — Pagina {id}</h1>"

# Correggi @app.route("/task/<int:id>") così che id in TASKS confronti interi con interi.
# Problema 3: manca il converter int (quindi id arriva come str e il confronto fallisce!)
# Problema 4: se il task non esiste, restituisce una stringa 200 invece di abort(404)
@app.route("/task/<int:id>")
def dettaglio_task(id):
    try:
        int(id)
    except:
        abort(500)
    else:
        if id in TASKS:
            return f"<h1>Task #{id}</h1><p>{TASKS[id]}</p>"
        else:            
            return "<h1>Task non trovato</h1>", 200

# 5 
# dettaglio_task      GET        /task/<int:id>         
# index               GET        /                      
# nuovo_task          GET, POST  /nuovo                 
# static              GET        /static/<path:filename>
# tasks_prima_pagina  GET        /tasks/<int:id>        
# tasks_prima_pagina  GET        /tasks/pagina/<int:id> 
@app.route("/nuovo", methods=["GET", "POST"])
def nuovo_task():
    return "<h1>Nuovo task</h1>"
    


if __name__=="__main__":
    app.run(debug=True)