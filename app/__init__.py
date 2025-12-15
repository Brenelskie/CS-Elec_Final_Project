from flask import Flask
from flask_jwt_extended import JWTManager
import os

jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config['JWT_SECRET_KEY'] = os.getenv(
        'JWT_SECRET_KEY',
        'super-secret-key-change-me'
    )
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600

    jwt.init_app(app)

    from app.routes import bp
    app.register_blueprint(bp, url_prefix="/api")

    return app
