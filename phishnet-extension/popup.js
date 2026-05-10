document.addEventListener("DOMContentLoaded", () => {
    const urlInput = document.getElementById("currentUrl");
    const checkBtn = document.getElementById("checkBtn");
    const resultDiv = document.getElementById("result");

    // Get current active tab URL
    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        if (tabs.length > 0) {
            urlInput.value = tabs[0].url;
        }
    });

    // Analyze website
    checkBtn.addEventListener("click", () => {
        const url = urlInput.value;

        if (!url) {
            resultDiv.innerHTML = "<span style='color:#ff4b5c'>No URL detected</span>";
            return;
        }

        resultDiv.innerHTML = "🔍 Scanning website...";

        fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        })
        .then(response => response.json())
        .then(data => {
            if (data.prediction === "phishing") {
                resultDiv.innerHTML = `
                    ❌ <span style="color:#ff4b5c">
                    PHISHING WEBSITE<br>
                    Confidence: ${data.confidence}%
                    </span>
                `;
            }
            else if (data.prediction === "suspicious") {
                resultDiv.innerHTML = `
                    ⚠️ <span style="color:#fbc531">
                    SUSPICIOUS WEBSITE<br>
                    Confidence: ${data.confidence}%<br>
                    Proceed with caution
                    </span>
                `;
            }
            else {
                resultDiv.innerHTML = `
                    ✅ <span style="color:#4cd137">
                    LEGITIMATE WEBSITE<br>
                    Confidence: ${data.confidence}%
                    </span>
                `;
            }
        })
        .catch(error => {
            console.error(error);
            resultDiv.innerHTML =
                "<span style='color:#ff4b5c'>Error connecting to backend</span>";
        });
    });
});
