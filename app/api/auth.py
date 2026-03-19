# flask-api-boilerplate/app/api/auth.py
import os
from functools import wraps
from flask import request, jsonify, current_app

# For simplicity, using a static API_KEY for MVP.
# In V2, this would be JWT or OAuth with a proper user management system.

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        # jwt is passed in the request header
        if 'X-API-KEY' in request.headers:
            token = request.headers['X-API-KEY']
        if not token:
            return jsonify({'message': 'API Key is missing!'}), 401
        
        # In a real app, you'd fetch the API_KEY from a database or a secure config
        # For this boilerplate, we use a simple environment variable.
        if token != os.getenv('API_KEY'):
            return jsonify({'message': 'API Key is invalid!'}), 401
        
        return f(*args, **kwargs)
    return decorated

# Helper function to generate a dummy API key for development
def generate_dummy_api_key():
    return os.urandom(24).hex() # Generates a random 48-character hex string

if __name__ == '__main__':
    # This block runs only when auth.py is executed directly for testing
    # It should not be part of the Flask app's normal startup
    print("Dummy API Key for testing/development:", generate_dummy_api_key())
