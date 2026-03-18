// Redirect if already logged in
if (getToken()) {
    window.location.href = 'dashboard.html';
}

document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const btn = document.getElementById('loginBtn');
    btn.disabled = true;
    btn.textContent = 'Signing in...';

    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;

    try {
        const response = await fetch(API.LOGIN, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (response.ok) {
            localStorage.setItem('token', data.token);
            localStorage.setItem('user', JSON.stringify(data.user));
            window.location.href = 'dashboard.html';
        } else {
            showAlert('alert', data.message || 'Invalid credentials', 'error');
        }
    } catch (err) {
        showAlert('alert', 'Cannot connect to server. Make sure all services are running.', 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Sign In';
    }
});
