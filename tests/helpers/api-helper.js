// API helper functions for test setup and cleanup

const API_BASE_URL = 'http://localhost:8080';

/**
 * Create user via API (for test setup)
 * @param {object} userData
 * @returns {Promise<object>} Response with token and user
 */
async function createUserViaAPI(userData) {
    const response = await fetch(`${API_BASE_URL}/api/auth/signup`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(userData)
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.message || 'Signup failed');
    }

    return await response.json();
}

/**
 * Login via API to get token
 * @param {string} username
 * @param {string} password
 * @returns {Promise<string>} JWT token
 */
async function loginViaAPI(username, password) {
    const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ username, password })
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.message || 'Login failed');
    }

    const data = await response.json();
    return data.token;
}

/**
 * Delete user via API (for test cleanup)
 * Deletes the user associated with the provided token
 * @param {string} token - JWT token
 * @returns {Promise<void>}
 */
async function deleteUserViaAPI(token) {
    const response = await fetch(`${API_BASE_URL}/api/users/deleteMyAccount`, {
        method: 'DELETE',
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        }
    });

    // Ignore 404 (not found), 401 (unauthorized), 403 (forbidden) - user may already be deleted
    if (!response.ok && response.status !== 404 && response.status !== 401 && response.status !== 403) {
        const error = await response.json();
        throw new Error(error.message || 'Delete failed');
    }
}

/**
 * Get user data via API
 * @param {string} token - JWT token
 * @returns {Promise<object>} User data
 */
async function getUserViaAPI(token) {
    const response = await fetch(`${API_BASE_URL}/api/users/getUser`, {
        method: 'GET',
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
        }
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.message || 'Get user failed');
    }

    return await response.json();
}

module.exports = {
    createUserViaAPI,
    loginViaAPI,
    deleteUserViaAPI,
    getUserViaAPI
};
