import sqlite3
from pathlib import Path
from config import DB_PATH
 

def db_get_conn_cursor():
    """ connessiona al db - restituisce conn e cursor - lascia la connessione al db aperta """
      
    conn = sqlite3.connect(DB_PATH / "utenti.db")
    cursor = conn.cursor()

    return conn, cursor

def db_crea():

    conn, cursor = db_get_conn_cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )

    conn.commit()   
    conn.close()

def db_verifica_se_esiste(username: str, email: str) -> bool:
    """ verifica se uno user o email esiste già nel database.
    In fase di registrazione, blocca la registrazione se uno di questi due
    valori è già presente nel database. 
    Restituisce True se esiste e False se non esiste"""

    conn, cursor = db_get_conn_cursor()
    cursor.execute(
        """SELECT username, email 
        FROM utenti
        WHERE username = ? OR email = ?
        """,
        (username, email)
        )
    
    esiste = cursor.fetchall()
    conn.close()

    if esiste:
        return True
    else:
        return False


def db_inserisci_nuovo_utente(
        username: str, 
        email: str, 
        password: str, 
        password_hash: str
        ):
    
    """ inserisce un nuovo utente nel db"""
    conn, cursor = db_get_conn_cursor()
    cursor.execute(
        """INSERT INTO utenti 
        (username, email, password, password_hash)
        VALUE (?, ?, ?, ?)""",
        (username, email, password, password_hash)
    )
    conn.commit()   
    conn.close()