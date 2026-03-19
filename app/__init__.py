# flask-api-boilerplate/app/__init__.py
from flask import Flask
import logging

# --- Configuration & Logging ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def create_app():
    app = Flask(__name__)

    # --- Import Blueprints ---
    from .api import api_bp
    app.register_blueprint(api_bp, url_prefix='/api/v1')

    logger.info("Flask application created.")
    return app
