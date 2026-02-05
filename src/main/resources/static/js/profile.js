// Profile page logic

// Redirect if not authenticated
redirectIfNotAuthenticated();

// Store original user data
let originalUserData = null;

// Fetch and pre-fill user data
async function loadProfileData() {
    try {
        const userData = await apiRequest('/api/users/getUser', 'GET', null, true);
        originalUserData = userData;

        // Pre-fill form
        document.getElementById('username').value = userData.username;
        document.getElementById('email').value = userData.email;
        document.getElementById('firstName').value = userData.firstName;
        document.getElementById('lastName').value = userData.lastName;
        document.getElementById('phoneNumber').value = userData.phoneNumber || '';

    } catch (error) {
        showError('profile-error', 'Failed to load profile data: ' + error.message);

        // If unauthorized, redirect to login
        if (error.message.includes('401') || error.message.includes('unauthorized')) {
            removeToken();
            window.location.href = '/index.html';
        }
    }
}

// Handle profile form submission
document.getElementById('profile-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    // Clear previous messages
    hideError('profile-error');
    hideError('profile-success');

    // Get form values
    const email = document.getElementById('email').value.trim();
    const firstName = document.getElementById('firstName').value.trim();
    const lastName = document.getElementById('lastName').value.trim();
    const phoneNumber = document.getElementById('phoneNumber').value.trim();

    // Validate email
    if (!validateEmail(email)) {
        showError('profile-error', 'Please enter a valid email address');
        return;
    }

    // Validate phone number if provided
    if (phoneNumber && !validatePhoneNumber(phoneNumber)) {
        showError('profile-error', 'Please enter a valid phone number');
        return;
    }

    // Disable submit button
    const submitButton = document.querySelector('button[data-testid="profile-save"]');
    submitButton.disabled = true;
    submitButton.textContent = 'Saving...';

    try {
        // Call update API
        await apiRequest('/api/users/updateUser', 'PUT', {
            email,
            firstName,
            lastName,
            phoneNumber: phoneNumber || undefined
        }, true);

        // Update original data
        originalUserData = { ...originalUserData, email, firstName, lastName, phoneNumber };

        // Show success message
        showError('profile-success', 'Profile updated successfully!');
        showToast('Profile updated successfully!', 'success');

        // Scroll to top to show success message
        window.scrollTo({ top: 0, behavior: 'smooth' });

    } catch (error) {
        // Show error message
        let errorMessage = error.message || 'Update failed. Please try again.';

        // Handle specific error cases
        if (errorMessage.includes('409') || errorMessage.toLowerCase().includes('already exists')) {
            errorMessage = 'Email already exists';
        }

        showError('profile-error', errorMessage);

    } finally {
        // Re-enable submit button
        submitButton.disabled = false;
        submitButton.textContent = 'Save Changes';
    }
});

// Handle cancel button
document.getElementById('cancel-btn').addEventListener('click', () => {
    // Reload form with original values
    if (originalUserData) {
        document.getElementById('email').value = originalUserData.email;
        document.getElementById('firstName').value = originalUserData.firstName;
        document.getElementById('lastName').value = originalUserData.lastName;
        document.getElementById('phoneNumber').value = originalUserData.phoneNumber || '';
    }

    // Clear messages
    hideError('profile-error');
    hideError('profile-success');

    showToast('Changes cancelled', 'info');
});

// Handle delete account button
document.getElementById('delete-account-btn').addEventListener('click', () => {
    showModal('delete-modal');
});

// Handle delete cancel
document.getElementById('delete-cancel-btn').addEventListener('click', () => {
    hideModal('delete-modal');
});

// Handle delete confirm
document.getElementById('delete-confirm-btn').addEventListener('click', async () => {
    // Disable button
    const deleteButton = document.getElementById('delete-confirm-btn');
    deleteButton.disabled = true;
    deleteButton.textContent = 'Deleting...';

    try {
        // Call delete API (new endpoint for self-deletion)
        await apiRequest('/api/users/deleteMyAccount', 'DELETE', null, true);

        // Clear token
        removeToken();

        // Show success message
        showToast('Account deleted successfully', 'success');

        // Redirect to login immediately
        window.location.href = '/index.html';

    } catch (error) {
        // Show error
        showError('profile-error', 'Failed to delete account: ' + error.message);
        hideModal('delete-modal');

        // Re-enable button
        deleteButton.disabled = false;
        deleteButton.textContent = 'Delete My Account';
    }
});

// Load profile data on page load
loadProfileData();
