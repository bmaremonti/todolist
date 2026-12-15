import os
from pathlib import Path
from dotenv import load_dotenv
from scripts.errors import MessaggiErrore

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" 

# print("prima >",os.getenv("SECRET_KEY")) # None

load_dotenv(BASE_DIR / ".env") # Carica nel sistema le variabili del file .env nella cartella del progetto

# print("dopo >",os.getenv("SECRET_KEY")) # la secret key

# TODO aggiunere path .db - verificare se bisogna prenderlo dall'env (probabile)

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    PERMANENT_SESSION_LIFETIME = 60 * 60 # durata sessione 1 ora
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False