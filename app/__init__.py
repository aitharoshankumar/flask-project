from flask import Flask
from .config import Config
from .extensions import db, migrate, jwt
from .error_handlers import register_error_handlers

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # register blueprints
    from .auth import auth_bp
    from .tasks import tasks_bp
    from .web import web_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(tasks_bp, url_prefix="/api/tasks")
    app.register_blueprint(web_bp)

    register_error_handlers(app)

    @app.get("/api/health")
    def health():
        return {"status": "ok"}, 200

    return app