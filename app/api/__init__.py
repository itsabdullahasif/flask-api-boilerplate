# flask-api-boilerplate/app/api/__init__.py
from flask import Blueprint

api_bp = Blueprint('api', __name__)

from . import routes, auth, schemas # Import routes, auth, schemas to register them with the blueprint
