- inizializzaione progetto/repo/venv/git
- creazione file base flask (app.py, index.html, style.css)
- generata chiave nel terminale (python -c "import secrets; print(secrets.token_hex(32))") e salvata in .env
- inizializzato file config.py
- creato nuovo branch "wip"
- salvataggio flag cookie in config.py
- aggiunto .env.example
- creata struttura base di cartelle (slide 10 - ho preso solo le cose che per ora conosco sclusi blueprints)
- installazione sqlalchemy (ci proviamo!)
- divisione file html con jinja
- aggiunto pacchetto dotenv per lettura variabili in .env
- abbandonata completamente idea sqlalchemy, troppa roba nuova tutta insieme, torno a sqlite3, 2 ore buttate nel cesso
- aggiunto scripts/crea_db.py per inizializzare il database con user/email e password
- form base
- fix path in app.py con sysù
- gestione moduli interni con pyproject.toml e pip install -e . | non sarà corretto, ma lo capisco
- arrivato al punto 4, onestamente non so come procedere, chi va dove e chi fa cosa. Per ora ho il link alla pagina per fare
la registrazione. Seguo l'istinto e faccio un modulo con funzioni dedicate alle validazioni.
- ho creato un file scripts/validazioni.py che richiamo in app.py 
from scripts.validazioni import (
    valida_email_registrazione,
    valida_password_registrazione,
    valida_username_registrazione
)