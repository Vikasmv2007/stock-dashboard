const API_URL = "http://127.0.0.1:8000";

function getToken() {
    const token = localStorage.getItem("token");
    if (!token) {
        window.location.href = "index.html";
    }
    return token;
}

async function fetchWithAuth(url, options = {}) {
    const token = getToken();
    const headers = {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`,
        ...options.headers
    };
    
    return fetch(url, { ...options, headers });
}

function logout() {
    localStorage.removeItem("token");
    window.location.href = "index.html";
}
