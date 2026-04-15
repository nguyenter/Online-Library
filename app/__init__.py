from __future__ import annotations

from flask import Flask

from app.admin import admin_bp
from app.dao.dao import init_database
from app.index import index_bp


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )

    init_database()
    app.register_blueprint(index_bp)
    app.register_blueprint(admin_bp)
    return app


app = create_app()
