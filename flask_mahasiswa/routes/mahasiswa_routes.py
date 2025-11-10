from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Mahasiswa
from datetime import datetime

mahasiswa_bp = Blueprint("mahasiswa_bp", __name__)

@mahasiswa_bp.route("/")
def index():
    data = Mahasiswa.query.all()
    return render_template("index.html", data=data)

@mahasiswa_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        nim = request.form["nim"]
        nama = request.form["nama"]
        tahun_masuk = request.form["tahun_masuk"]
        alamat = request.form["alamat"]
        tanggal_lahir = datetime.strptime(request.form["tanggal_lahir"], "%Y-%m-%d")

        new_mhs = Mahasiswa(
            nim=nim, nama=nama, tahun_masuk=tahun_masuk,
            alamat=alamat, tanggal_lahir=tanggal_lahir
        )

        try:
            db.session.add(new_mhs)
            db.session.commit()
            flash("Mahasiswa berhasil ditambahkan!", "success")
        except Exception as e:
            db.session.rollback()
            flash(f"Error: {e}", "danger")

        return redirect(url_for("mahasiswa_bp.index"))

    return render_template("tambah.html")
