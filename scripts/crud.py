import sqlite3
from pathlib import Path
from config import DB_PATH
from typing import Literal
 

def db_get_conn_cursor():
    """ connessiona al db - restituisce conn e cursor - lascia la connessione al db aperta """
      
    conn = sqlite3.connect(DB_PATH / "utenti.db")
    cursor = conn.cursor()

    return conn, cursor

def db_crea():

    conn, cursor = db_get_conn_cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS utenti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
        """
    )

    conn.commit()   
    conn.close()


def db_inserisci_nuovo_utente(
        username: str, 
        email: str,
        password_hash: str
        ):
    
    """ inserisce un nuovo utente nel db"""
    conn, cursor = db_get_conn_cursor()

    # OK CON QUESTO VEDO ESATTAMENTE L'ERRORE IN RENDER sqlite3.IntegrityError
    # sqlite3.IntegrityError: UNIQUE constraint failed: utenti.email

    # cursor.execute(
    # """INSERT INTO utenti 
    # (username, email, password_hash)
    # VALUES (?, ?, ?)""",
    # (username, email, password_hash)
    # )
    # conn.close()

    try:
        cursor.execute(
            """INSERT INTO utenti 
            (username, email, password_hash)
            VALUES (?, ?, ?)""",
            (username, email, password_hash)
        )
        conn.commit()  

    except sqlite3.IntegrityError as e:
        conn.rollback()
        raise
    
    finally:
        conn.close()