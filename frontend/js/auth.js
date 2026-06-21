const API_URL = "http://127.0.0.1:8000";

function showError(message) {
    const errorDiv = document.getElementById("error-message");
    errorDiv.textContent = message;
    errorDiv.classList.remove("error-hidden");
    errorDiv.classList.add("error-visible");
}

async function register() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    if (!email || !password) {
        showError("Email and password required");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            showError("");
            alert("Registration successful! Now login.");
            document.getElementById("email").value = "";
            document.getElementById("password").value = "";
        } else {
            showError(data.detail || "Registration failed");
        }
    } catch (error) {
        showError("Error: " + error.message);
    }
}

async function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    if (!email || !password) {
        showError("Email and password required");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            // Save token and redirect
            localStorage.setItem("token", data.access_token);
            window.location.href = "dashboard.html";
        } else {
            showError(data.detail || "Login failed");
        }
    } catch (error) {
        showError("Error: " + error.message);
    }
}
