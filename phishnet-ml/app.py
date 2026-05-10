from flask import Flask, request, jsonify
import pickle
from urllib.parse import urlparse

from feature_extractor import extract_features

app = Flask(__name__)

# -------------------------------
# Load trained ML model
# -------------------------------
with open("phishing_model.pkl", "rb") as file:
    model = pickle.load(file)

# -------------------------------
# Trusted domain whitelist
# -------------------------------
TRUSTED_DOMAINS = [
    "google.com",
    "youtube.com",
    "amazon.com",
    "facebook.com",
    "microsoft.com",
    "apple.com",
    "github.com",
    "linkedin.com",
    "twitter.com",
    "instagram.com"
]

@app.route("/")
def home():
    return "PhishNet.AI Backend is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"]

    # -------------------------------
    # Extract domain
    # -------------------------------
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower().replace("www.", "")

    # -------------------------------
    # Rule-based trusted domain check
    # -------------------------------
    if domain in TRUSTED_DOMAINS:
        return jsonify({
            "url": url,
            "prediction": "legitimate",
            "confidence": 99.9,
            "method": "whitelist"
        })

    # -------------------------------
    # ML-based prediction
    # -------------------------------
    features = extract_features(url)
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0]

    confidence = round(probability[prediction] * 100, 2)

    # -------------------------------
    # Final decision logic
    # -------------------------------
    if prediction == 1 and confidence < 70:
        final_result = "suspicious"
    elif prediction == 1:
        final_result = "phishing"
    else:
        final_result = "legitimate"

    return jsonify({
        "url": url,
        "prediction": final_result,
        "confidence": confidence,
        "method": "machine_learning"
    })

if __name__ == "__main__":
    app.run(debug=True)
