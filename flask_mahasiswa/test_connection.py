from config import DATABASE_URI
from sqlalchemy import create_engine

print("🔍 Mencoba koneksi ke database...")
print("DATABASE_URI:", DATABASE_URI)

try:
    # buat koneksi langsung ke PostgreSQL
    engine = create_engine(DATABASE_URI)
    connection = engine.connect()
    print("✅ Koneksi ke PostgreSQL BERHASIL!")
    connection.close()
except Exception as e:
    print("❌ Gagal konek ke database!")
    print("Error:", e)
