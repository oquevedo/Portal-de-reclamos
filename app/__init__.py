import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=False)

    app.config.from_mapping(
        SECRET_KEY=os.getenv("PORTAL_SECRET_KEY", "dev"),
        SQLALCHEMY_DATABASE_URI=os.getenv("PORTAL_DATABASE_URL", "sqlite:///portal.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)

    from . import models  # noqa: F401
    from .views import main_bp

    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()

    return app
