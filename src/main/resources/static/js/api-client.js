// HTTP Client with JWT support

/**
 * Make an API request with automatic JWT header injection
 * @param {string} endpoint - API endpoint path (e.g., '/api/auth/login')
 * @param {string} method - HTTP method (GET, POST, PUT, DELETE)
 * @param {object|null} body - Request body (will be JSON stringified)
 * @param {boolean} includeAuth - Whether to include Authorization header
 * @returns {Promise<object>} The response data
 * @throws {Error} If the request fails
 */
async function apiRequest(endpoint, method = 'GET', body = null, includeAuth = true) {
    const headers = {
        'Content-Type': 'application/json'
    };

    // Add Authorization header if includeAuth is true and token exists
    if (includeAuth) {
        const token = getToken();
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
    }

    const options = {
        method,
        headers
    };

    // Add body for non-GET requests
    if (body && method !== 'GET') {
        options.body = JSON.stringify(body);
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);

        // Handle no content response (204)
        if (response.status === 204) {
            return null;
        }

        // Parse JSON response
        const data = await response.json();

        // Check if response is ok
        if (!response.ok) {
            // Throw error with message from API or default message
            throw new Error(data.message || `HTTP ${response.status}: ${response.statusText}`);
        }

        return data;
    } catch (error) {
        // Re-throw network errors or API errors
        if (error instanceof TypeError) {
            throw new Error('Network error: Unable to connect to server');
        }
        throw error;
    }
}
