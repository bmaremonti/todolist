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

def db_esiste(campo: Literal["username", "email"], getform) -> bool:
    """ verifica se uno user o email esiste già nel database.
    In fase di registrazione, blocca la registrazione se uno di questi due
    valori è già presente nel database. 
    Restituisce True se esiste e False se non esiste"""

    if campo == "username" or campo == "email":
        conn, cursor = db_get_conn_cursor()

        cursor.execute(
            f"""SELECT {campo} FROM utenti
            WHERE {campo} = ? """,
            (getform,) # TODO qui va il valore del form
            )

        esiste = cursor.fetchall() # True se non è vuoto
        conn.close()

        if esiste:
            return True

    return False


def db_inserisci_nuovo_utente(
        username: str, 
        email: str,
        password_hash: str
        ):
    
    """ inserisce un nuovo utente nel db"""
    conn, cursor = db_get_conn_cursor()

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
        raise e
    finally:
        conn.close()