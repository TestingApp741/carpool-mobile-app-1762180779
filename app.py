from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from pathlib import Path
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

BASE_DIR = Path(__file__).resolve().parent


@app.route("/")
def index():
    """
    Serve the smoke-test HTML page to render the UI without requiring Flask static folders.
    """
    return send_from_directory(BASE_DIR, "test_index.html")


@app.route("/api/health")
def health():
    """
    Health check endpoint for automated monitoring.
    Returns a simple JSON indicating the service status.
    """
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    host = os.getenv("CARPOOL_APP_HOST", "localhost")
    port = int(os.getenv("CARPOOL_APP_PORT", 7182))
    app.run(host=host, port=port)