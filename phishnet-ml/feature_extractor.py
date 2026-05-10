import re
import tldextract
from urllib.parse import urlparse

SUSPICIOUS_KEYWORDS = [
    "login", "verify", "secure", "update",
    "account", "bank", "payment", "signin"
]

def extract_features(url):
    features = []

    # 1. URL Length
    features.append(len(url))

    # 2. HTTPS present
    features.append(1 if url.startswith("https") else 0)

    # 3. IP address in URL
    ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"
    features.append(1 if re.search(ip_pattern, url) else 0)

    # 4. Number of subdomains
    extracted = tldextract.extract(url)
    subdomain_count = len(extracted.subdomain.split(".")) if extracted.subdomain else 0
    features.append(subdomain_count)

    # 5. '@' symbol
    features.append(1 if "@" in url else 0)

    # 6. Suspicious keywords
    features.append(
        1 if any(keyword in url.lower() for keyword in SUSPICIOUS_KEYWORDS) else 0
    )

    return features
