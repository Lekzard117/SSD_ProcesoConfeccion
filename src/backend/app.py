import os
import logging
import time
from flask import Flask, request
from src.backend.config import Config
from src.backend.extensions import db, migrate, jwt, cors
from src.backend.api.auth import auth_bp
from src.backend.api.orders import orders_bp
from src.backend.api.garments import garments_bp
from src.backend.api.production import production_bp


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    logging.basicConfig(
        level=logging.INFO,
        format='{"time": "%(asctime)s", "level": "%(levelname)s", "module": "%(name)s", "message": "%(message)s"}',
    )
    app.logger.setLevel(logging.INFO)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    app.register_blueprint(auth_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(garments_bp)
    app.register_blueprint(production_bp)

    @app.before_request
    def before_request():
        request._start_time = time.time()

    @app.after_request
    def after_request(response):
        duration = time.time() - request._start_time
        app.logger.info(
            "request", extra={
                "method": request.method,
                "path": request.path,
                "status": response.status_code,
                "duration_ms": round(duration * 1000, 2),
            }
        )
        return response

    @app.route("/api/health")
    def health():
        return {"status": "ok"}

    return app
