// Dashboard page logic

// Redirect if not authenticated
redirectIfNotAuthenticated();

// Fetch and display user data
async function loadUserData() {
    try {
        // Call API to get user data
        const userData = await apiRequest('/api/users/getUser', 'GET', null, true);

        // Display user data
        document.getElementById('user-name').textContent = userData.firstName || userData.username;
        document.getElementById('user-username').textContent = userData.username;
        document.getElementById('user-email').textContent = userData.email;
        document.getElementById('user-fullname').textContent = `${userData.firstName} ${userData.lastName}`;
        document.getElementById('user-phone').textContent = userData.phoneNumber || 'Not provided';

    } catch (error) {
        showToast('Failed to load user data: ' + error.message, 'error');

        // If unauthorized, clear token and redirect to login
        if (error.message.includes('401') || error.message.includes('unauthorized')) {
            removeToken();
            window.location.href = '/index.html';
        }
    }
}

// Logout functionality
document.getElementById('logout-btn').addEventListener('click', () => {
    // Clear token
    removeToken();

    // Show toast
    showToast('Logged out successfully', 'info');

    // Redirect to login
    setTimeout(() => {
        window.location.href = '/index.html';
    }, 500);
});

// Load user data on page load
loadUserData();
