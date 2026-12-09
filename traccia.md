# Traccia Progetto Finale — Applicazione Web Sicura in Flask

Questa guida definisce i requisiti minimi, l'architettura e il flusso di lavoro per realizzare il progetto finale.  
Il percorso è diviso in **macrosezioni numerate** per tenere traccia in modo chiaro dello stato di avanzamento.

> **Estensioni Flask vs Implementazione Manuale**  
> Per molte funzionalità sono indicate le relative **cartelle numerate del corso** che mostrano le estensioni ufficiali/consigliate di Flask e/o relativa teoria. **A scelta**, puoi decidere di utilizzare l'estensione proposta oppure implementare la stessa logica **a mano** (l'importante è garantire lo stesso livello di sicurezza e funzionamento).

---

## Report Continuo delle Decisioni (Trasversale)

In parallelo allo sviluppo di tutte le sezioni, mantieni un **report continuo** (es. un file `REPORT.md` nella root del progetto) in cui annoti:
- Scelte architetturali (es. estensione Flask vs implementazione manuale).
- Decisioni di sicurezza adottate e motivazioni (es. algoritmo di hashing, attributi cookie, regole di validazione).
- Struttura delle tabelle e relazioni del database.
- Risultati dei test di sicurezza (attacchi simulati e verifica del blocco).

---

## 1. Setup Ambiente, Repository e Configurazione

**Riferimenti corso:** `2_setup_flask`, `10_struttura_progetto`

- **Repository Git:**
  - Inizializza il repository locale (`git init`) e collegalo al repository remoto su GitHub.
  - Crea un `.gitignore` adeguato (escludendo `venv/`, `__pycache__/`, `.env`, file `.db`/`.sqlite`, ecc.).
  - Lavora su un **branch secondario** (es. `dev` o `feature/auth`); il merge su `main` va eseguito solo **alla fine** del progetto.
- **Ambiente Virtuale e Dipendenze:**
  - Crea e attiva un `venv`.
  - Mantieni aggiornato `requirements.txt` (`pip freeze > requirements.txt`).
- **Configurazione e Variabili d'Ambiente:**
  - Crea un file di configurazione (es. `config.py`) che legga le impostazioni sensibili da **variabili d'ambiente** (es. tramite `.env` + `python-dotenv`, senza mai committare `.env` su Git).
  - Configura almeno: `SECRET_KEY`, configurazione database, e flag di sicurezza per i cookie di sessione.
  - Crea un file `.env.example` da caricare su Github, per permettere a chi clona di avere un quadro completo delle variabili d'ambiente.

---

## 2. Architettura del Progetto (Blueprint) e Database Relazionale

**Riferimenti corso:** `10_struttura_progetto`, `11_database_flask_sqlalchemy`, `14_migrazioni_flask_migrate` *(opzionale, vs query sql grezze)*

- **Struttura a Blueprint:**
  - Separa l'applicazione usando le **Blueprint** standard di Flask (es. `auth`, `main`/`profile`, `admin`, ed eventuali blueprint per la parte bonus).
  - Centralizza l'inizializzazione dell'app (Application Factory `create_app()` o struttura modulare equivalente).
- **Database Relazionale:**
  - Progetta **tabelle relazionate** (es. `users` + almeno un'altra tabella collegata da chiave esterna, come `roles`, `profiles`).
  - Prevedi **almeno due ruoli** (es. `user` e `admin`).

> **Hint — `current_app` e `g` (solo versione SQL grezzo):**  
> - **`current_app`** è un *application context proxy* che punta all'istanza Flask attiva in quel momento: permette di accedere a configurazione e logger (es. `current_app.config["DATABASE"]`) dentro blueprint e moduli separati senza importare direttamente `app` ed evitando import circolari ([Docs: Application Context](https://flask.palletsprojects.com/en/stable/appcontext/)).  
> - **`g`** (*global* per-request) è un oggetto temporaneo legato alla singola richiesta HTTP: i dati salvati su `g` (es. la connessione al DB) restano disponibili per tutta la durata della richiesta e vengono distrutti automaticamente al termine ([Docs: `flask.g`](https://flask.palletsprojects.com/en/stable/api/#flask.g)).
> ```python
> from flask import current_app, g
> def get_db():
>     if "db" not in g:
>         g.db = sqlite3.connect(current_app.config["DATABASE"])
>     return g.db
> ```
> **Hint — SQLAlchemy 2.0 moderno (versione con estensioni):**  
> Usa `Mapped` e `mapped_column` nei modelli e `db.select(...)` al posto del vecchio `Model.query`:
> ```python
> id: Mapped[int] = mapped_column(primary_key=True)
> user = db.session.scalar(db.select(User).where(User.username == username))
> ```

---

## 3. Struttura Template Jinja2, Componenti e Macro

**Riferimenti corso:** `4_routing`, `6_template_jinja`

- **Eredità e Componenti:**
  - Crea un `base.html` centralizzato con struttura HTML, import CSS e gestione centralizzata dei messaggi `flash`.
  - Usa l'eredità dei template (`{% extends "base.html" %}`, `{% block ... %}`) e componenti riutilizzabili (`{% include ... %}` per navbar, footer, form parziali, ecc...).
  - Crea almeno `index.html`, `registra.html`, `login.html`, `profilo.html` e la dashboard amministrativa `admin-dashboard.html`.
- **Link e Redirect Dinamici:**
  - Gestisci tutti i link nei template e tutti i `redirect(...)` nelle view esclusivamente tramite `url_for(...)`.
  - Usa `flash(...)` per segnalare tutti i feedback (successo, errore, avviso), crea `alert` personalizzati dipendentemente dallo stato dei flash.
- **Macro Jinja2 (Dashboard Admin):**
  - Implementa **almeno una `macro` Jinja2** per renderizzare in modo dinamico le tabelle nella **dashboard amministrativa** (es. tabella utenti/risorse generata dinamicamente da intestazioni e righe passate alla macro).

---

## 4. Registrazione Utente e Sicurezza degli Input

**Riferimenti corso:** `7_form_e_metodi_http`, `13_form_robuste_flask_wtf` *(opzionale, vs validazione e token CSRF manuali)*

- **Form di Registrazione:**
  - Campi minimi: `username`, `email`, `password`, `conferma_password`.
  - Protezione **anti-CSRF** attiva sul form.
  - In caso di errore di validazione, **precompila i campi** (esclusa la password) per migliorare la User Experience (`UX`) e mostra feedback chiaro tramite `flash` o errori di campo.

> **Hint — Confronto sicuro del token CSRF (`hmac.compare_digest`):**  
> Se gestisci il CSRF a mano, non usare `==` per confrontare i token: usa `hmac.compare_digest(token, expected)` per evitare timing attack sul confronto stringa.
- **Validazione e Normalizzazione Input:**
  - Applica la **normalizzazione solo sugli input necessari** (es. `.strip()` e `.lower()` su `email` e `username`; **mai** modificare la `password`).
  - **Username:** lunghezza minima **3 caratteri**, consentiti solo caratteri alfanumerici e lo spazio.
  - **Email:** validazione basica di formato (es. regex semplice o validatore email).
  - **Password:** almeno **1 maiuscola**, **1 minuscola**, **1 numero** e **1 simbolo tra quelli sicuri** (escludere apici `'`, `"`, trattini `--` e `;` per prevenire rischi di injection).
  - Verifica che `password` e `conferma_password` coincidano.
- **Salvataggio Sicuro:**
  - Esegui l'**hashing della password** (es. `werkzeug.security.generate_password_hash`) prima dell'inserimento nel DB.
  - A registrazione completata: `redirect` al login + messaggio `flash` di conferma.

---

## 5. Login, Rate Limiting, Timing Attack e Sessioni

**Riferimenti corso:** `8_sessioni_e_cookie`, `12_autenticazione_flask_login` *(opzionale, vs sessione Flask manuale)*, `15_sessioni_serverside_flask_session` *(opzionale)*, `16_dos_flask_limiter` *(opzionale, vs rate limit manuale)*

- **Protezione Brute Force:**
  - Limita i tentativi di login (massimo **3 richieste per minuto**).
- **Form di Login:**
  - Validazione input semplificata (non serve riapplicare tutte le regole di complessità della registrazione, ma mantenere protezione CSRF e precompilazione campo username/email in caso di errore), spiega perchè è sufficiente e una validazione semplificata in fase di login.
- **Verifica Credenziali e Difesa da Timing Attack:**
  - Cerca l'utente nel DB tramite `email` o `username` (o entrambi, in questo caso gestirlo dinamicamente).
  - Confronta la password inserita con l'hash salvato nel DB.
  - **Se l'utente non viene trovato:** esegui comunque un controllo fittizio dell'hash (dummy check) per mantenere **tempistiche di risposta uniformi** e non rivelare all'attaccante se l'utente esiste.
  - **Feedback sempre generico:** in caso di utente inesistente o password errata, mostra sempre lo stesso messaggio generico: **`"Credenziali non valide"`**.

> **Hint — Dummy hash check:**  
> Precalcola un hash fittizio all'avvio (`DUMMY_HASH = generate_password_hash("DummyP@ss1!")`) e, quando `user is None`, esegui comunque `check_password_hash(DUMMY_HASH, password)` prima di restituire `"Credenziali non valide"`.
- **Sessione e Cookie Sicuri:**
  - Crea la sessione utente (es. sessione client firmata di Flask con `SECRET_KEY` o `Flask-Login`/`Flask-Session`).
  - Imposta gli attributi di protezione sui cookie (`HttpOnly=True`, `SameSite='Lax'` o `'Strict'`, `Secure=True` in produzione/HTTPS) per mitigare XSS e CSRF.
  - A login riuscito: `redirect` verso `/profilo` (tramite `url_for`).

---

## 6. Autorizzazione, CRUD Proprietario e Ruoli

**Riferimenti corso:** `5_request_e_response`, `9_errori_logging_debug`, `12_autenticazione_flask_login` *(opzionale)*

- **Protezione Endpoint:**
  - Proteggi le rotte riservate: accessibili **solo se autenticato** (altrimenti redirect al login con `flash`).
- **CRUD Completo e Controllo Ownership:**
  - Garantisci il **CRUD completo** (Visualizza, Crea/Modifica, Elimina) sul proprio profilo e/o sulle proprie risorse.
  - Sugli URL parametrizzati (es. `/users/<id>` o `/risorse/<id>`), verifica **sempre** non solo che l'utente sia autenticato, ma anche che sia il **proprietario** della risorsa (oppure `admin`), bloccando accessi non autorizzati (es. `403 Forbidden`).
  - Proteggi la **dashboard amministrativa** in modo che sia accessibile **solo** agli utenti autenticati e con ruolo `admin`.

---

## 7. Verifica di Sicurezza (Test degli Attacchi)

**Riferimenti corso:** `9_errori_logging_debug`

Una volta implementata ciascuna feature, **verifica attivamente** che gli attacchi corrispondenti vengano bloccati:
- **SQL Injection:** prova a inserire payload (es. `' OR 1=1 --`, `; DROP TABLE`) nei form di login/registrazione e negli URL parametrizzati.
- **XSS (Cross-Site Scripting):** prova a inserire `<script>alert(1)</script>` nei campi di input e verifica l'escaping automatico di Jinja2 e la protezione `HttpOnly` sui cookie.
- **CSRF:** prova a inviare una richiesta POST senza token CSRF valido e verifica il rifiuto.
- **Broken Access Control:** da utente loggato `user`, prova ad accedere/modificare/eliminare `/users/<altro_id>` o la dashboard `/admin` e verifica il blocco.
- **Brute Force:** supera le 3 richieste/minuto sul login e verifica l'attivazione del blocco (429 Too Many Requests).
- **User Enumeration / Timing:** verifica che il login errato restituisca sempre `"Credenziali non valide"` sia per utente inesistente che per password errata.

---

## 8. Estensione Bonus e Chiusura (Merge)

- **Bonus (a piacere):** estendi il progetto con una funzionalità tematica (es. gestione articoli, task, prenotazioni, inventario) sfruttando il sistema di autenticazione, le Blueprint, le tabelle relazionate con `JOIN` e il controllo di ownership appena impostati.
- **Chiusura:**
  - Aggiorna `requirements.txt` e `REPORT.md`.
  - Esegui il **merge su `main`** del branch di sviluppo.
