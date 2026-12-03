# Come funziona Flask: Server, Client e Flusso dei Dati

## Che vuol dire che la tua app Python è un "server"?

La parola **server** spaventa perché sembra un armadio pieno di cavi in una sala fredda. In realtà, in questo contesto, è semplicemente **un programma che sta in ascolto e serve risposte** quando viene chiamato.

* **Il tuo PC (o la tua app Flask)** fa da **server**: sta lì fermo, aperto nel terminale, in attesa di richieste.
* **Il browser (Chrome, Edge, ecc.)** fa da **client**: è chi fa la domanda (*"Ehi, mi fai vedere questa pagina?"*).
* **Host** vuol dire semplicemente *"chi ospita"*: in questo momento l'host è il tuo stesso computer (di solito all'indirizzo locale del tipo `127.0.0.1` o `localhost` su una porta come `5000`). Non c'è nessun file `.html` salvato sul disco per la pagina `/prova`: la pagina **nasce al volo** dentro Python quando arriva la richiesta.

---

## Cosa fa ogni pezzo del codice

* **`from flask import Flask` e `app = Flask(__name__)`**: crei la tua applicazione web. `app` è l'oggetto che gestisce le richieste e le risposte.
* **`@app.route("/prova")`**: è un cartello stradale dentro la tua app. Dice a Flask: *"Se qualcuno chiede l'indirizzo che finisce con `/prova`, chiama la funzione subito sotto"*.
* **`def ...(): return "<h1>ciao</h1>"`**: è la risposta vera e propria. Quando scatta quel percorso, Python esegue la funzione e restituisce una stringa di testo scritta in HTML (`<h1>ciao</h1>`).
* **`if __name__ == "__main__": app.run(debug=True)`**: avvia il server in locale e resta in ascolto. `debug=True` serve durante lo studio perché se modifichi il codice e salvi, il server si riavvia da solo e mostra eventuali errori in modo più leggibile.

---

## Il flusso dei dati passo passo

Immagina di aprire il browser e andare su `http://127.0.0.1:5000/prova`:

1. **Il browser invia una richiesta:** chiede al tuo PC la risorsa `/prova`.
2. **Flask intercetta l'indirizzo:** controlla i suoi "cartelli" (`@app.route`) e trova la corrispondenza con `"/prova"`.
3. **Python esegue la funzione:** manda in esecuzione la `def` collegata a quella rotta e ottiene il valore di `return` (`"<h1>ciao</h1>"`).
4. **Flask rimanda la risposta al browser:** prende quella stringa e la spedisce indietro al browser.
5. **Il browser la disegna:** Chrome legge `<h1>ciao</h1>`, capisce che è un titolo grande e ti mostra **ciao** sullo schermo.

---

## Come verificare che sta funzionando

1. Avvia lo script Python dal terminale e guarda l'output: devi vedere una riga che indica l'indirizzo locale (spesso `http://127.0.0.1:5000`) e il fatto che il debugger è attivo.
2. Apri il browser e vai su `http://127.0.0.1:5000/prova`: devi vedere la parola **ciao** formattata come intestazione principale.
3. Prova a visitare un percorso che non hai definito, come `http://127.0.0.1:5000/non-esiste`: il browser mostrerà una pagina di errore **404 (Not Found)** perché non c'è nessuna rotta collegata a quell'indirizzo.

---
## Esempio con `<h1>ciao</h1>`

### `app.py`

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/prova")
def test():
    # Qui faccio tutti i miei bei calcoli
    return "<h1>ciao</h1>"

if __name__ == "__main__":
    app.run(debug=True)
```
---
## Esempio completo con `render_template`

### `app.py`

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/prova")
def test():
    # Qui faccio tutti i miei bei calcoli
    return render_template("index.html", nome="mariorossi")

if __name__ == "__main__":
    app.run(debug=True)
```

### `templates/index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <p>1-il tuo browser 'client' ha mandato una richiesta -> ([http://127.0.0.1:5000/prova?completato=true](http://127.0.0.1:5000/prova?completato=true))</p>
    <p>2-il tuo server locale (la tua app python) ha ricevuto la richiesta, e la sta processando
    eseguendo la funzione con l'url associato -@app.route("/prova")-def test()-</p>
    <p>3-quello che vedi scritto in questa pagina è il return della tua funzione 'test'</p>
    <p>flusso - richiesta (da browser) -> elaborazione server (app python) -> risposta dal server e invio al client (vedo il return scritto nella pagina)</p>
    <h1>{{nome}}</h1>
</body>
</html>
```