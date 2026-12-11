""" RACCOLTA FUNZIONI USATE PER LA VALIDAZIONE DEI DATI NEI FORM """
import re # le regex me le sto facendo scrivere dall'ai
from scripts.errors import ErroriRegistrazione as e
from scripts.crud import db_esiste

def valida_username_registrazione(username: str) -> bool:
    """valida lo username inserito in fase di registrazione
    Username: lunghezza minima 3 caratteri, consentiti solo caratteri alfanumerici e lo spazio."""

    return bool(re.fullmatch(r"[A-Za-z0-9 ]{3,}", username))

def valida_email_registrazione(email: str) -> bool:
    """valida la mail inserita in fase di registrazione
    Email: validazione basica di formato (es. regex semplice o validatore email)
    controlliamo che sia scritta in un formato qualcosa @ qualcosa . qualcosa"""

    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))

# esempio password valida da usare nei test di registrazione ChiaveTest99@!.
def valida_password_registrazione(password: str) -> bool:
    """valida la password inserita in fase di registrazione
    Password: almeno 1 maiuscola, 1 minuscola, 1 numero e 1 simbolo tra quelli sicuri 
    (escludere apici ', ", trattini -- e ; per prevenire rischi di injection)."""

    simboli_sicuri = r"!@#$%^&*()_+=?~.,:/\\\[\]{}|"

    pattern = (
        r"^(?=.*[A-Z])"  # almeno 1 maiuscola
        r"(?=.*[a-z])"  # almeno 1 minuscola
        r"(?=.*\d)"  # almeno 1 cifra
        rf"(?=.*[{simboli_sicuri}])"  # almeno 1 simbolo sicuro
        r"(?!.*--)"  # non contiene '--'
        rf"[A-Za-z0-9{simboli_sicuri}]+$"  # solo caratteri permessi dall'inizio alla fine
    )

    return bool(re.match(pattern, password))

def valida_conferma_password_registrazione(
    password: str, 
    conferma_password: str) -> bool:
    """confronta se gli input del form password e conferma password corrispondono"""

    return password == conferma_password

def valida_registrazione(
        username: str,
        email: str,
        password: str,
        conferma_password: str) -> dict[str, str]:
    
    """Valida i campi di registrazione e restituisce un dict {campo: messaggio_errore}.
        Se il dizionario è vuoto, tutti i campi sono validi."""

    # sostituito il singolo valore bool di proima con il truthiness del dict
    errori: dict[str, str] = {}

    if not valida_username_registrazione(username):
        errori["username"] = e.USERNAME_NON_VALIDO

    if not valida_email_registrazione(email):
        errori["email"] = e.EMAIL_NON_VALIDA

    if not valida_password_registrazione(password):
        errori["password"] = e.PASSWORD_NON_VALIDA

    if not valida_conferma_password_registrazione(password, conferma_password):
        errori["conferma_password"] = e.CONFERMA_PASSWORD_DIVERSA

    return errori
    # la key del dict è il name dell'input del form - il valore del dict è il value dell'input del form

def valida_esiste(username: str,email: str) -> dict: 
    """Verifica se username o email esistono già nel database e associa
        il relativo messaggio di errore ai campi già presenti.
        Restituisce un dizionario con i messaggi di errore per i campi
        trovati(username o email), oppure un dizionario vuoto se non ci sono duplicati."""
    
    errori = {}

    if db_esiste(username):
        errori["username"] = e.USERNAME_ESISTENTE

    if db_esiste(email):
        errori["email"] = e.EMAIL_ESISTENTE

    return errori




