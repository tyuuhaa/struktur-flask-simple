from flask import Flask
from config import DATABASE_URI
from models import db
from routes.mahasiswa_routes import mahasiswa_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "supersecretkey"

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(mahasiswa_bp)

if __name__ == "__main__":
    app.run(debug=True)
