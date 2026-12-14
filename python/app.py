from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Welcome to my Python application."

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "python-app"
    })

@app.route("/info")
def info():
    return jsonify({
        "application": "Python Flask App",
        "version": "1.0.0"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)