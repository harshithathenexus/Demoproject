requireAuth();

async function loadProfile() {
    try {
        const response = await fetch(API.GET_USER, {
            headers: authHeaders()
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const user = await response.json();

        // Update sidebar
        const initials = ((user.firstName || user.username || '?')[0]).toUpperCase();
        document.getElementById('avatarInitial').textContent = initials;
        document.getElementById('profileName').textContent =
            [user.firstName, user.lastName].filter(Boolean).join(' ') || user.username;
        document.getElementById('profileUsername').textContent = `@${user.username}`;
        document.getElementById('profileEmail').textContent = `📧 ${user.email}`;
        document.getElementById('profilePhone').textContent = user.phoneNumber ? `📞 ${user.phoneNumber}` : '';

        const roleEl = document.getElementById('profileRole');
        roleEl.textContent = user.role || 'USER';
        roleEl.className = `badge ${user.role === 'ADMIN' ? 'badge-admin' : 'badge-user'}`;

        // Pre-fill form
        document.getElementById('firstName').value = user.firstName || '';
        document.getElementById('lastName').value = user.lastName || '';
        document.getElementById('email').value = user.email || '';
        document.getElementById('phoneNumber').value = user.phoneNumber || '';

    } catch (err) {
        showAlert('alert', 'Failed to load profile. Is user-service running?', 'error');
    }
}

document.getElementById('updateForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const btn = document.getElementById('updateBtn');
    btn.disabled = true;
    btn.textContent = 'Saving...';

    const body = {
        firstName:   document.getElementById('firstName').value.trim() || null,
        lastName:    document.getElementById('lastName').value.trim() || null,
        email:       document.getElementById('email').value.trim() || null,
        phoneNumber: document.getElementById('phoneNumber').value.trim() || null,
    };

    try {
        const response = await fetch(API.UPDATE_USER, {
            method: 'PUT',
            headers: authHeaders(),
            body: JSON.stringify(body)
        });

        const data = await response.json();

        if (response.ok) {
            showAlert('alert', 'Profile updated successfully!', 'success');
            // Update stored user
            localStorage.setItem('user', JSON.stringify(data));
            loadProfile();
        } else {
            showAlert('alert', data.message || 'Update failed', 'error');
        }
    } catch (err) {
        showAlert('alert', 'Error updating profile', 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Save Changes';
    }
});

async function deleteAccount() {
    if (!confirm('Are you sure you want to delete your account? This cannot be undone.')) return;

    try {
        const response = await fetch(API.DELETE_MY_ACCOUNT, {
            method: 'DELETE',
            headers: authHeaders()
        });

        if (response.ok) {
            alert('Your account has been deleted.');
            logout();
        } else {
            const data = await response.json();
            showAlert('alert', data.message || 'Failed to delete account', 'error');
        }
    } catch (err) {
        showAlert('alert', 'Error deleting account', 'error');
    }
}

loadProfile();
