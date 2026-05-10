from feature_extractor import extract_features

test_url = "http://secure-login-paypal.verify-user.example"

features = extract_features(test_url)

print("Extracted Features:", features)
