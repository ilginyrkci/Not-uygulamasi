# init_db.py
import sqlite3  # SQLite veritabanı için

# Veritabanı dosyasını oluştur veya bağlan
conn = sqlite3.connect("notes.db")
c = conn.cursor()  # Cursor ile SQL sorguları çalıştırılır

# notes tablosunu oluştur
c.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  # Her not için otomatik artan ID
    title TEXT NOT NULL,                   # Başlık boş olamaz
    content TEXT                           # İçerik isteğe bağlı
)
""")

# Değişiklikleri kaydet
conn.commit()

# Bağlantıyı kapat
conn.close()

print("Database oluşturuldu ✅")
