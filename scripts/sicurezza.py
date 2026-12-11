from werkzeug.security import generate_password_hash

def crea_hash_password(password: str) -> str:
    """Genera l'hash della password da salvare"""
    return generate_password_hash(password)