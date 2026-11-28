from flask import Flask, jsonify, Blueprint
from extensions import db, jwt_manager, cors, migrate

from config import Config
from .models import *
from .routes import user_bp, role_bp, permission_bp
from .utils.error_handlers import register_errorhandlers
from .utils.favicon import get_favicon

def create_app(class_config: type[Config] = Config):
    app = Flask(__name__)
    app.config.from_object(class_config)
     
    db.init_app(app)
    jwt_manager.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(
        app,
        resources={"/*": {"origins": app.config.get("FRONTEND_URL", "http://127.0.0.1:5173")}},
        supports_credentials=True
    )

    # parent_api_url
    api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")
    api_v1.register_blueprint(user_bp)
    api_v1.register_blueprint(role_bp)
    api_v1.register_blueprint(permission_bp)
    app.register_blueprint(api_v1)

    # utility route for favicon error_handlers
    register_errorhandlers(app)
    get_favicon(app)

    # Fron model of user
    User
    Role
    Permission

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "status": "ok",
            "started_endpoint_url": "api/v1"
        }), 200

    return app
