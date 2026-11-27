"""Run helper that starts the Flask application defined in app.py."""
from app import app


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
