""" RACCOLTA FUNZIONI USATE PER LA VALIDAZIONE DEI DATI NEI FORM """
import re # le regex me le sto facendo scrivere dall'ai

def valida_username_registrazione(username: str) -> bool:
    """valida lo username inserito in fase di registrazione
    Username: lunghezza minima 3 caratteri, consentiti solo caratteri alfanumerici e lo spazio."""

    return bool(re.fullmatch(r"[A-Za-z0-9 ]{3,}", username))

def valida_email_registrazione(email: str) -> bool:
    """valida la mail inserita in fase di registrazione
    Email: validazione basica di formato (es. regex semplice o validatore email)
    controlliamo che sia scritta in un formato qualcosa @ qualcosa . qualcosa"""

    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))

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
        conferma_password: str) -> bool:
    
    """legge i dati del form ed esegue le validazioni per ogni campo.
    Restituisce True se tutte le validazioni sono passate"""

    if valida_username_registrazione(username):
        if valida_email_registrazione(email):
            if valida_password_registrazione(password):
                if valida_conferma_password_registrazione(
                    password,
                    conferma_password):

                    return True
    return False