// All services via API Gateway
const REGISTRATION_BASE = 'http://localhost:8080';
const AUTH_BASE         = 'http://localhost:8080';
const USER_BASE         = 'http://localhost:8080';

const API = {
    SIGNUP:            `${REGISTRATION_BASE}/api/register/signup`,
    LOGIN:             `${AUTH_BASE}/api/auth/login`,
    VALIDATE:          `${AUTH_BASE}/api/auth/validate`,
    GET_USER:          `${USER_BASE}/api/users/getUser`,
    GET_ALL_USERS:     `${USER_BASE}/api/users/getAllUsers`,
    UPDATE_USER:       `${USER_BASE}/api/users/updateUser`,
    DELETE_USER:       `${USER_BASE}/api/users/deleteUser`,
    DELETE_MY_ACCOUNT: `${USER_BASE}/api/users/deleteMyAccount`,
};

function getToken() {
    return localStorage.getItem('token');
}

function getUser() {
    const u = localStorage.getItem('user');
    return u ? JSON.parse(u) : null;
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = 'index.html';
}

function requireAuth() {
    if (!getToken()) {
        window.location.href = 'index.html';
    }
}

function authHeaders() {
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${getToken()}`
    };
}

function showAlert(elementId, message, type = 'error') {
    const el = document.getElementById(elementId);
    if (!el) return;
    el.textContent = message;
    el.className = `alert alert-${type} show`;
    setTimeout(() => el.classList.remove('show'), 5000);
}
