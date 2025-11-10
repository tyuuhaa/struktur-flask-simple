import os
from dotenv import load_dotenv

# Lokasi file .env
env_path = os.path.join(os.path.dirname(__file__), '.env')
print("🔍 Mencari .env di:", env_path)

# Load file .env
loaded = load_dotenv(dotenv_path=env_path)
print("✅ File .env terbaca:", loaded)
print("📂 File ada?", os.path.exists(env_path))

# Ambil variabel
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

print("DB_USER:", DB_USER)
print("DB_PASS:", DB_PASS)
print("DB_HOST:", DB_HOST)
print("DB_NAME:", DB_NAME)

# Buat URI database
DATABASE_URI = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

# pastikan variabel ini tersedia di luar file
__all__ = ["DATABASE_URI"]
