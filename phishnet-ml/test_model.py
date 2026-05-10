import pickle
from feature_extractor import extract_features

# Load trained model
with open("phishing_model.pkl", "rb") as file:
    model = pickle.load(file)

def predict_url(url):
    features = extract_features(url)
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0]

    return prediction, probability

# Test URLs
test_urls = [
    "https://google.com",
    "https://amazon.in",
    "http://secure-login-paypal.verify-user.example",
    "http://bank-update-alert.example"
]

for url in test_urls:
    pred, prob = predict_url(url)

    if pred == 1:
        print(f"❌ PHISHING DETECTED → {url}")
        print(f"   Confidence: {prob[1]*100:.2f}%")
    else:
        print(f"✅ LEGITIMATE WEBSITE → {url}")
        print(f"   Confidence: {prob[0]*100:.2f}%")

    print("-" * 60)
