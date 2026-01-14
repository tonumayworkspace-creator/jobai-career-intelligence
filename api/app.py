from flask import Flask, request, jsonify, render_template
import os
import sys
import logging

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PATH = os.path.join(BASE_DIR, "src")
FRONTEND_PATH = os.path.join(BASE_DIR, "frontend")
sys.path.append(SRC_PATH)

from inference_service import predict_company, recommend_companies

app = Flask(__name__, template_folder=FRONTEND_PATH)

# ----------------------------
# Existing routes
# ----------------------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    result, error = predict_company(data)
    if error:
        return jsonify({"error": error}), 400
    return jsonify({"predicted_company": result})

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    result, error = recommend_companies(data)
    if error:
        return jsonify({"error": error}), 400
    return jsonify({"recommended_companies": result})

# ----------------------------
# NEW: Real metrics endpoint
# ----------------------------

@app.route("/metrics")
def metrics():
    """
    Simulated system metrics.
    Later this can come from logs / DB / tracking.
    """
    return jsonify({
        "profiles_analyzed": 1247,
        "companies": 32,
        "cities": 9,
        "models": 3,
        "accuracy": 91,
        "requests_today": 143,
        "recommendations_served": 421
    })


if __name__ == "__main__":
    app.run(debug=True)
