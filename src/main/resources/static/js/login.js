// Login page logic

// Redirect if already authenticated
redirectIfAuthenticated();

// Get form and error container
const loginForm = document.getElementById('login-form');
const errorContainer = document.getElementById('login-error');

// Handle form submission
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    // Clear previous errors
    hideError('login-error');

    // Get form values
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;

    // Basic validation
    if (!username) {
        showError('login-error', 'Username is required');
        return;
    }

    if (!password) {
        showError('login-error', 'Password is required');
        return;
    }

    // Disable submit button
    const submitButton = loginForm.querySelector('button[type="submit"]');
    submitButton.disabled = true;
    submitButton.textContent = 'Signing in...';

    try {
        // Call login API
        const response = await apiRequest('/api/auth/login', 'POST', {
            username,
            password
        }, false); // Don't include auth header for login

        // Store token
        setToken(response.token);

        // Show success message
        showToast('Login successful!', 'success');

        // Redirect to dashboard
        setTimeout(() => {
            window.location.href = '/dashboard.html';
        }, 500);

    } catch (error) {
        // Show error message
        showError('login-error', error.message || 'Login failed. Please try again.');

        // Re-enable submit button
        submitButton.disabled = false;
        submitButton.textContent = 'Sign In';
    }
});
