const BASE_URL = "http://127.0.0.1:8000";

// =========================
// Summarize
// =========================

async function summarizeText() {

    const text = document.getElementById("summaryText").value.trim();

    if (!text) {
        alert("Please enter some text.");
        return;
    }

    try {

        const response = await fetch(`${BASE_URL}/summarize/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text
            })
        });

        if (!response.ok)
            throw new Error("Failed to summarize text.");

        const data = await response.json();

        document.getElementById("summaryResult").textContent =
            data.summary;

        loadHistory();

    } catch (error) {

        alert(error.message);

    }

}



// =========================
// Translate
// =========================

async function translateText() {

    const text = document.getElementById("translateText").value.trim();

    const language = document.getElementById("language").value;

    if (!text) {
        alert("Please enter some text.");
        return;
    }

    try {

        const response = await fetch(`${BASE_URL}/translate/`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text,
                target_language: language
            })

        });

        if (!response.ok)
            throw new Error("Translation failed.");

        const data = await response.json();

        document.getElementById("translateResult").textContent =
            data.translated_text;

        loadHistory();

    }

    catch (error) {

        alert(error.message);

    }

}



// =========================
// Generate Email
// =========================

async function generateEmail() {

    const purpose = document.getElementById("purpose").value.trim();

    const tone = document.getElementById("tone").value;

    if (!purpose) {
        alert("Please enter the purpose.");
        return;
    }

    try {

        const response = await fetch(`${BASE_URL}/generate-email/`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                purpose: purpose,
                tone: tone
            })

        });

        if (!response.ok)
            throw new Error("Email generation failed.");

        const data = await response.json();

        document.getElementById("emailResult").textContent =
            data.email;

        loadHistory();

    }

    catch (error) {

        alert(error.message);

    }

}



// =========================
// History
// =========================

async function loadHistory() {

    try {

        const response = await fetch(`${BASE_URL}/history/`);

        if (!response.ok)
            throw new Error("Unable to load history.");

        const data = await response.json();

        document.getElementById("historyResult").textContent =
            JSON.stringify(data, null, 4);

    }

    catch (error) {

        document.getElementById("historyResult").textContent =
            error.message;

    }

}



// Load history automatically

window.onload = function () {

    loadHistory();

};