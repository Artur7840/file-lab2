const API_BASE = '/api';

async function fetchJson(url, options = {}) {
    const headers = { 'Content-Type': 'application/json', ...options.headers };
    const res = await fetch(url, { ...options, headers });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
}

// ---------- Favorites localStorage ----------
function getFavorites() {
    const fav = localStorage.getItem('favorites');
    return fav ? JSON.parse(fav) : [];
}

function saveFavorites(favs) {
    localStorage.setItem('favorites', JSON.stringify(favs));
}

function addFavorite(exId) {
    let favs = getFavorites();
    if (!favs.includes(exId)) {
        favs.push(exId);
        saveFavorites(favs);
    }
}

function removeFavorite(exId) {
    let favs = getFavorites();
    favs = favs.filter(id => id != exId);
    saveFavorites(favs);
}

function isFavorite(exId) {
    return getFavorites().includes(exId);
}

// ---------- Nav logout (удаляем токен из localStorage, но он больше не нужен) ----------
document.addEventListener('DOMContentLoaded', () => {
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.onclick = () => {
            localStorage.removeItem('access_token');
            window.location.href = 'login.html';
        };
    }
});