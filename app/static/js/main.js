// Fungsi utilitas bersama antar modul

async function postJSON(url, payload) {
    const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });
    if (!res.ok) {
        throw new Error("Request gagal: " + res.status);
    }
    return res.json();
}

function showError(container, message) {
    container.innerHTML = '<p class="error-message">' + message + '</p>';
}
