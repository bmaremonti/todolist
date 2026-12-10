class MessaggiErrore:
    """Base per i messaggi di errore dell'applicazione."""


class ErroriRegistrazione(MessaggiErrore):
    USERNAME_NON_VALIDO = (
        "Username non valido: servono almeno 3 caratteri (solo lettere, numeri e spazi)."
    )
    EMAIL_NON_VALIDA = (
        "Email non valida: inserisci un indirizzo nel formato nome@dominio.estensione."
    )
    PASSWORD_NON_VALIDA = (
        "Password non valida: servono maiuscola, minuscola, numero e un simbolo sicuro "
        "(niente ', \", ; o --)."
    )
    CONFERMA_PASSWORD_DIVERSA = (
        "La conferma password non coincide con la password."
    )


class ErroriLogin(MessaggiErrore):
    CREDENZIALI_NON_VALIDE = "Email o password non corretti."

e = ErroriRegistrazione()
print(e.USERNAME_NON_VALIDO)
