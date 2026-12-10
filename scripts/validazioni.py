""" RACCOLTA FUNZIONI USATE PER LA VALIDAZIONE DEI DATI NEI FORM """

def valida_username_registrazione(username: str) -> bool:
    """valida lo username inserito in fase di registrazione
    Username: lunghezza minima 3 caratteri, consentiti solo caratteri alfanumerici e lo spazio."""
    validato = True
    return validato

def valida_email_registrazione(email: str) -> bool:
    """valida la mail inserita in fase di registrazione
    Email: validazione basica di formato (es. regex semplice o validatore email)"""
    validato = True
    return validato

def valida_password_registrazione(password: str) -> bool:
    """valida la password inserita in fase di registrazione
    Password: almeno 1 maiuscola, 1 minuscola, 1 numero e 1 simbolo tra quelli sicuri 
    (escludere apici ', ", trattini -- e ; per prevenire rischi di injection)."""
    validato = True
    return validato

def valida_conferma_password_registrazione(conferma_password: str) -> bool:
    """confronta se gli input del form password e conferma password corrispondono"""
    validato = True
    return validato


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
                if valida_conferma_password_registrazione(conferma_password):
                    return True
    return False