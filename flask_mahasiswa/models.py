from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Mahasiswa(db.Model):
    __tablename__ = "mahasiswa"

    nim = db.Column(db.String, primary_key=True, unique=True, nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    tahun_masuk = db.Column(db.String(4), nullable=False)
    alamat = db.Column(db.Text, nullable=True)
    tanggal_lahir = db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f"<Mahasiswa {self.nim} - {self.nama}>"
