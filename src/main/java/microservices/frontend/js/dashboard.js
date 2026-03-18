requireAuth();

const currentUser = getUser();

// Set welcome message
if (currentUser) {
    document.getElementById('welcomeMsg').textContent =
        `Welcome, ${currentUser.firstName || currentUser.username}!`;
    document.getElementById('loggedInUser').textContent = currentUser.username;
}

async function loadUsers() {
    try {
        const response = await fetch(API.GET_ALL_USERS, {
            headers: authHeaders()
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const users = await response.json();

        document.getElementById('loadingLabel').textContent = `${users.length} users`;
        document.getElementById('totalUsers').textContent = users.length;
        document.getElementById('activeUsers').textContent = users.filter(u => u.role).length;

        const tbody = document.getElementById('usersTable');

        if (users.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7" class="loading">No users found</td></tr>';
            return;
        }

        tbody.innerHTML = users.map((user, i) => `
            <tr>
                <td>${i + 1}</td>
                <td><strong>${user.username}</strong></td>
                <td>${user.email}</td>
                <td>${[user.firstName, user.lastName].filter(Boolean).join(' ') || '—'}</td>
                <td>
                    <span class="badge ${user.role === 'ADMIN' ? 'badge-admin' : 'badge-user'}">
                        ${user.role || 'USER'}
                    </span>
                </td>
                <td><span class="badge badge-active">Active</span></td>
                <td>
                    ${currentUser && currentUser.role === 'ADMIN' && currentUser.id !== user.id
                        ? `<button class="btn-sm btn-delete" onclick="deleteUser(${user.id}, '${user.username}')">Delete</button>`
                        : '—'
                    }
                </td>
            </tr>
        `).join('');

    } catch (err) {
        document.getElementById('usersTable').innerHTML =
            '<tr><td colspan="7" class="loading">Failed to load users. Is user-service running?</td></tr>';
    }
}

async function deleteUser(id, username) {
    if (!confirm(`Are you sure you want to delete user "${username}"?`)) return;

    try {
        const response = await fetch(`${API.DELETE_USER}?id=${id}`, {
            method: 'DELETE',
            headers: authHeaders()
        });

        if (response.ok) {
            showAlert('alert', `User "${username}" deleted successfully`, 'success');
            loadUsers();
        } else {
            const data = await response.json();
            showAlert('alert', data.message || 'Failed to delete user', 'error');
        }
    } catch (err) {
        showAlert('alert', 'Error deleting user', 'error');
    }
}

async function searchUser() {
    const input = document.getElementById('searchInput').value.trim();
    if (!input) {
        showAlert('alert', 'Enter a username or ID to search', 'error');
        return;
    }

    const isId = /^\d+$/.test(input);
    const url = isId
        ? `${API.GET_USER}?id=${input}`
        : `${API.GET_USER}?username=${encodeURIComponent(input)}`;

    try {
        const response = await fetch(url, { headers: authHeaders() });

        if (response.status === 401) { logout(); return; }

        if (!response.ok) {
            const data = await response.json();
            showAlert('alert', data.message || 'User not found', 'error');
            return;
        }

        const user = await response.json();
        const tbody = document.getElementById('usersTable');

        tbody.innerHTML = `
            <tr class="search-result-row">
                <td>—</td>
                <td><strong>${user.username}</strong></td>
                <td>${user.email}</td>
                <td>${[user.firstName, user.lastName].filter(Boolean).join(' ') || '—'}</td>
                <td>
                    <span class="badge ${user.role === 'ADMIN' ? 'badge-admin' : 'badge-user'}">
                        ${user.role || 'USER'}
                    </span>
                </td>
                <td><span class="badge badge-active">Active</span></td>
                <td>
                    ${currentUser && currentUser.role === 'ADMIN' && currentUser.id !== user.id
                        ? `<button class="btn-sm btn-delete" onclick="deleteUser(${user.id}, '${user.username}')">Delete</button>`
                        : '—'
                    }
                </td>
            </tr>
        `;
        document.getElementById('loadingLabel').textContent = '1 result';
        showAlert('alert', `Found user: ${user.username}`, 'success');

    } catch (err) {
        showAlert('alert', 'Search failed. Is user-service running?', 'error');
    }
}

function clearSearch() {
    document.getElementById('searchInput').value = '';
    loadUsers();
}

document.getElementById('searchInput').addEventListener('keydown', (e) => {
    if (e.key === 'Enter') searchUser();
});

// Load users on page load
loadUsers();
