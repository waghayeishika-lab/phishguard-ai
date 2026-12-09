
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os

app = Flask(__name__)
CORS(app)

model = joblib.load("phishguard_model.joblib")

@app.route("/")
def home():
    return "PhishGuard AI Backend is Running!"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        email_text = data.get("email_text", "")

        if not email_text.strip():
            return jsonify({"error": "Please enter email text"}), 400

        prediction = int(model.predict([email_text])[0])
        probabilities = model.predict_proba([email_text])[0]

        label = "Phishing" if prediction == 1 else "Legitimate"

        return jsonify({
            "prediction": label,
            "confidence": round(float(max(probabilities)) * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
      
