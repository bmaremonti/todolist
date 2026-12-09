import sqlite3
from pathlib import Path
from config import BASE_DIR

def crea_db():
    db_path = BASE_DIR / "data"

    # 1. Connessione al database (lo crea se non esiste)
    conn = sqlite3.connect(db_path / "utenti.db") # estensione del file più precisa: .sqlite3

    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )

    # 4. Salva le modifiche
    conn.commit()

    # 5. Chiudi la connessione
    conn.close()