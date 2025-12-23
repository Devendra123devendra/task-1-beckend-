from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return "Flask backend is running 🚀"

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///comments.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    from app.routes.comments import comment_bp
    app.register_blueprint(comment_bp)

    with app.app_context():
        db.create_all()

    return app
