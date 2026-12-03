from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify(message="Versi 1: Halo dari pipeline CI/CD!")

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/version")
def version():
    return {"version": "1.0.0"}
