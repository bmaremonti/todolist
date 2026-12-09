from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

try:
    with open(BASE_DIR / ".env", "r", encoding="utf-8") as f:
        SECRET_KEY = f.read()
except:
    print("Permesso negato")