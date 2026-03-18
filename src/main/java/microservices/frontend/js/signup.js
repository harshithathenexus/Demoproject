// Redirect if already logged in
if (getToken()) {
    window.location.href = 'dashboard.html';
}

document.getElementById('signupForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const btn = document.getElementById('signupBtn');
    btn.disabled = true;
    btn.textContent = 'Creating account...';

    const body = {
        username:    document.getElementById('username').value.trim(),
        email:       document.getElementById('email').value.trim(),
        password:    document.getElementById('password').value,
        firstName:   document.getElementById('firstName').value.trim() || null,
        lastName:    document.getElementById('lastName').value.trim() || null,
        phoneNumber: document.getElementById('phoneNumber').value.trim() || null,
    };

    try {
        const response = await fetch(API.SIGNUP, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body)
        });

        const data = await response.json();

        if (response.ok) {
            showAlert('alert', 'Account created successfully! Redirecting to login...', 'success');
            setTimeout(() => window.location.href = 'index.html', 2000);
        } else {
            const msg = data.message || Object.values(data.errors || {}).join(', ') || 'Registration failed';
            showAlert('alert', msg, 'error');
        }
    } catch (err) {
        showAlert('alert', 'Cannot connect to server. Make sure all services are running.', 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Create Account';
    }
});
