// Authentication utility functions

/**
 * Get JWT token from localStorage
 * @returns {string|null} The stored token or null
 */
function getToken() {
    return localStorage.getItem(TOKEN_KEY);
}

/**
 * Store JWT token in localStorage
 * @param {string} token - The JWT token to store
 */
function setToken(token) {
    localStorage.setItem(TOKEN_KEY, token);
}

/**
 * Remove JWT token from localStorage
 */
function removeToken() {
    localStorage.removeItem(TOKEN_KEY);
}

/**
 * Check if user is authenticated
 * @returns {boolean} True if token exists
 */
function isAuthenticated() {
    return getToken() !== null;
}

/**
 * Redirect to login if not authenticated (for protected pages)
 */
function redirectIfNotAuthenticated() {
    if (!isAuthenticated()) {
        window.location.href = '/index.html';
    }
}

/**
 * Redirect to dashboard if already authenticated (for login/signup pages)
 */
function redirectIfAuthenticated() {
    if (isAuthenticated()) {
        window.location.href = '/dashboard.html';
    }
}
