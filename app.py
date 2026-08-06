from pathlib import Path
from flask import Flask, render_template
from config import Config
from models import db
from routes.store import store_bp
from routes.cart import cart_bp
from services.seed import seed_database


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Path(app.root_path, "database").mkdir(exist_ok=True)
    db.init_app(app)
    app.register_blueprint(store_bp)
    app.register_blueprint(cart_bp)

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    with app.app_context():
        db.create_all()
        seed_database()
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
