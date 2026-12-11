class MessaggiErrore:
    """Base per i messaggi di errore dell'applicazione."""


class ErroriRegistrazione(MessaggiErrore):
    USERNAME_NON_VALIDO = (
        "Username non valido: servono almeno 3 caratteri "
        "(solo lettere, numeri e spazi)."
    )
    EMAIL_NON_VALIDA = (
        "Email non valida: inserisci un indirizzo nel formato "
        "nome@dominio.estensione."
    )
    PASSWORD_NON_VALIDA = (
        "Password non valida: almeno 1 maiuscola, 1 minuscola, "
        "1 numero - (esclusi ', \", ; o --)."
    )
    CONFERMA_PASSWORD_DIVERSA = (
        "La conferma password non coincide con la password."
    )
    USERNAME_ESISTENTE = ("username già esistente.")
    EMAIL_ESISTENTE = ("email già esistente")


class ErroriLogin(MessaggiErrore):
    CREDENZIALI_NON_VALIDE = (
        "Credenziali non valide: controlla email e password."
    )