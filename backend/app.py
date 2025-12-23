from flask import Flask, jsonify, request  # Flask framework ve JSON işlemleri için
from flask_cors import CORS               # CORS için (frontend farklı portta çalışıyorsa izin verir)
import sqlite3                             # SQLite veritabanı için

# Flask uygulamasını başlat
app = Flask(__name__)
CORS(app)  # Tüm domainlerden gelen istekleri izin ver

# Veritabanı dosyası
DB = "notes.db"

# Veritabanı bağlantısı fonksiyonu
def get_db_connection():
    conn = sqlite3.connect(DB)  # DB dosyasına bağlan
    conn.row_factory = sqlite3.Row  # Satırları dictionary gibi kullanabilmek için
    return conn

# -------------------------
# Tüm notları getirme endpoint'i
# -------------------------
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()  # DB bağlantısı aç
    notes = conn.execute("SELECT * FROM notes").fetchall()  # Tüm notları al
    conn.close()  # Bağlantıyı kapat
    return jsonify([dict(note) for note in notes])  # Notları JSON olarak döndür

# -------------------------
# Not ekleme endpoint'i
# -------------------------
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()  # Frontend'den gelen JSON verisini al
    title = data.get("title")  # Başlık
    content = data.get("content")  # İçerik
    conn = get_db_connection()  # DB bağlantısı aç
    conn.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)", 
        (title, content)
    )  # Notu ekle
    conn.commit()  # Değişiklikleri kaydet
    conn.close()   # Bağlantıyı kapat
    return jsonify({"message": "Not eklendi"}), 201  # Başarılı mesaj ve HTTP 201

# -------------------------
# Not silme endpoint'i
# -------------------------
@app.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    conn = get_db_connection()  # DB bağlantısı aç
    conn.execute("DELETE FROM notes WHERE id=?", (id,))  # ID'ye göre sil
    conn.commit()  # Değişiklikleri kaydet
    conn.close()  # Bağlantıyı kapat
    return jsonify({"message": "Not silindi"}), 200  # Başarılı mesaj ve HTTP 200

# Uygulamayı çalıştır
if __name__ == "__main__":
    app.run(debug=True)  # Debug modu açık, localhost:5000
