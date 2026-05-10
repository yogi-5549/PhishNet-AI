function analyzeURL() {
    const url = document.getElementById("urlInput").value;
    const resultDiv = document.getElementById("result");

    if (url === "") {
        resultDiv.innerHTML = "<span style='color:#ff4b5c'>Please enter a URL</span>";
        return;
    }

    // Temporary demo logic (replace with backend later)
    if (url.includes("login") || url.includes("verify")) {
        resultDiv.innerHTML = "❌ <span style='color:#ff4b5c'>Phishing Website Detected</span>";
    } else {
        resultDiv.innerHTML = "✅ <span style='color:#4cd137'>This website appears legitimate</span>";
    }
}
