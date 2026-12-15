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

def db_cerca_utente(
        username: str, 
        email: str
        ):
    """Cerca un utente tramite username o email"""

    conn, cursor = db_get_conn_cursor()

    try:
        cursor.execute(
            """SELECT username, email, password_hash 
            FROM utenti 
            WHERE username = ? OR email = ?""",
            (username, email)
        )

    except sqlite3.IntegrityError as e:
        conn.rollback()
        raise
    
    finally:
        conn.close()
    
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
        raise
    
    finally:
        conn.close()