# flask-api-boilerplate/app.py

from flask_api_boilerplate.app import create_app

app = create_app()

if __name__ == "__main__":
    # For development, run the Flask server directly.
    # In production, use a WSGI server like Gunicorn.
    app.run(debug=True, host='0.0.0.0', port=5000)
