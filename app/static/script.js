document.getElementById("analyzeBtn").onclick = async () => {
    const text = document.getElementById("inputText").value.trim();
    const errorEl = document.getElementById("error");
    const resultEl = document.getElementById("result");

    errorEl.classList.add("hidden");
    resultEl.classList.add("hidden");

    if (!text) {
        errorEl.textContent = "Please enter text.";
        errorEl.classList.remove("hidden");
        return;
    }

    try {
        const response = await fetch("/v1/sentiment", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text })
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Unknown error");
        }

        const data = await response.json();

        document.getElementById("label").textContent = data.label;
        document.getElementById("score").textContent = data.score.toFixed(3);
        document.getElementById("latency").textContent = data.latency_ms;

        resultEl.classList.remove("hidden");

    } catch (err) {
        errorEl.textContent = err.message;
        errorEl.classList.remove("hidden");
    }
};

