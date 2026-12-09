from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

try:
    with open(BASE_DIR / ".env", "r", encoding="utf-8") as f:
        SECRET_KEY = f.read()
except:
    SECRET_KEY = None # TODO controllare dopo se ha senso

MAX_AGE = 60 * 60 # durata sessione 1 ora
HTTPONLY = True # javascript bloccati
SAMESITE = "Lax" # protezione da siti esterni
SECURE = False 