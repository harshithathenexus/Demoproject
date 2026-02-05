# React Integration Guide

## Backend Configuration Complete ✅

Your Spring Boot backend is now configured to work seamlessly with React!

## Backend API Base URL

```
http://localhost:8080
```

## Available API Endpoints

### Authentication APIs (No JWT Required)

#### 1. **Signup**
```javascript
POST http://localhost:8080/api/auth/signup
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123",
  "firstName": "John",
  "lastName": "Doe",
  "phoneNumber": "+1234567890"
}

Response:
{
  "token": "eyJhbGc...",
  "type": "Bearer",
  "expiresIn": 86400000,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    ...
  }
}
```

#### 2. **Login**
```javascript
POST http://localhost:8080/api/auth/login
Content-Type: application/json

{
  "username": "john_doe",  // or email
  "password": "password123"
}

Response: Same as Signup
```

#### 3. **Validate Token**
```javascript
GET http://localhost:8080/api/auth/validate
Authorization: Bearer <token>

Response:
{
  "valid": true
}
```

### User Management APIs (JWT Required)

#### 4. **Get User**
```javascript
// Get current authenticated user
GET http://localhost:8080/api/users/getUser
Authorization: Bearer <token>

// Get user by ID
GET http://localhost:8080/api/users/getUser?id=1
Authorization: Bearer <token>

// Get user by username
GET http://localhost:8080/api/users/getUser?username=john_doe
Authorization: Bearer <token>
```

#### 5. **Get All Users**
```javascript
GET http://localhost:8080/api/users/getAllUsers
Authorization: Bearer <token>

Response:
[
  {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "firstName": "John",
    "lastName": "Doe",
    "phoneNumber": "+1234567890",
    "createdAt": "2024-01-30T10:00:00",
    "updatedAt": "2024-01-30T10:00:00"
  },
  ...
]
```

#### 6. **Update User**
```javascript
// Update current user
PUT http://localhost:8080/api/users/updateUser
Authorization: Bearer <token>
Content-Type: application/json

{
  "firstName": "Jane",
  "lastName": "Smith",
  "email": "jane@example.com",
  "phoneNumber": "+0987654321"
}

// Update user by ID
PUT http://localhost:8080/api/users/updateUser?id=1
Authorization: Bearer <token>
Content-Type: application/json

{
  "firstName": "Updated Name"
}
```

#### 7. **Delete User**
```javascript
// Delete current user
DELETE http://localhost:8080/api/users/deleteUser
Authorization: Bearer <token>

// Delete user by ID
DELETE http://localhost:8080/api/users/deleteUser?id=1
Authorization: Bearer <token>

Response:
{
  "message": "User account deleted successfully"
}
```

---

## React Setup Guide

### 1. Create React App

```bash
# Using Create React App
npx create-react-app user-management-frontend
cd user-management-frontend

# Or using Vite (Recommended - Faster)
npm create vite@latest user-management-frontend -- --template react
cd user-management-frontend
npm install
```

### 2. Install Axios for API Calls

```bash
npm install axios
```

### 3. Create API Service File

Create `src/services/api.js`:

```javascript
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8080';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Auth APIs
export const authAPI = {
  signup: (userData) => api.post('/api/auth/signup', userData),
  login: (credentials) => api.post('/api/auth/login', credentials),
  validateToken: (token) => api.get('/api/auth/validate', {
    headers: { Authorization: `Bearer ${token}` }
  }),
};

// User APIs
export const userAPI = {
  getCurrentUser: () => api.get('/api/users/getUser'),
  getUserById: (id) => api.get(`/api/users/getUser?id=${id}`),
  getUserByUsername: (username) => api.get(`/api/users/getUser?username=${username}`),
  getAllUsers: () => api.get('/api/users/getAllUsers'),
  updateUser: (id, userData) => {
    const url = id ? `/api/users/updateUser?id=${id}` : '/api/users/updateUser';
    return api.put(url, userData);
  },
  deleteUser: (id) => {
    const url = id ? `/api/users/deleteUser?id=${id}` : '/api/users/deleteUser';
    return api.delete(url);
  },
};

export default api;
```

### 4. Example React Component - Login

Create `src/components/Login.jsx`:

```javascript
import React, { useState } from 'react';
import { authAPI } from '../services/api';

function Login() {
  const [credentials, setCredentials] = useState({
    username: '',
    password: ''
  });
  const [error, setError] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const response = await authAPI.login(credentials);

      // Save token to localStorage
      localStorage.setItem('token', response.data.token);
      localStorage.setItem('user', JSON.stringify(response.data.user));

      console.log('Login successful!', response.data);
      // Redirect to dashboard or home page

    } catch (err) {
      setError(err.response?.data?.message || 'Login failed');
    }
  };

  return (
    <div>
      <h2>Login</h2>
      <form onSubmit={handleLogin}>
        <input
          type="text"
          placeholder="Username or Email"
          value={credentials.username}
          onChange={(e) => setCredentials({...credentials, username: e.target.value})}
        />
        <input
          type="password"
          placeholder="Password"
          value={credentials.password}
          onChange={(e) => setCredentials({...credentials, password: e.target.value})}
        />
        <button type="submit">Login</button>
      </form>
      {error && <p style={{color: 'red'}}>{error}</p>}
    </div>
  );
}

export default Login;
```

### 5. Example React Component - User List

Create `src/components/UserList.jsx`:

```javascript
import React, { useState, useEffect } from 'react';
import { userAPI } from '../services/api';

function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const response = await userAPI.getAllUsers();
      setUsers(response.data);
      setLoading(false);
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to fetch users');
      setLoading(false);
    }
  };

  const handleDelete = async (userId) => {
    try {
      await userAPI.deleteUser(userId);
      // Refresh the list
      fetchUsers();
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to delete user');
    }
  };

  if (loading) return <div>Loading...</div>;
  if (error) return <div style={{color: 'red'}}>{error}</div>;

  return (
    <div>
      <h2>All Users</h2>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Username</th>
            <th>Email</th>
            <th>Name</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {users.map(user => (
            <tr key={user.id}>
              <td>{user.id}</td>
              <td>{user.username}</td>
              <td>{user.email}</td>
              <td>{user.firstName} {user.lastName}</td>
              <td>
                <button onClick={() => handleDelete(user.id)}>Delete</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default UserList;
```

### 6. Start Development

```bash
# Start your Spring Boot backend (Terminal 1)
cd /Users/mac/task1
mvn spring-boot:run

# Start your React frontend (Terminal 2)
cd user-management-frontend
npm start  # or: npm run dev (for Vite)
```

Your React app will run on `http://localhost:3000` (or `http://localhost:5173` for Vite)

---

## Environment Variables (Optional)

Create `.env` file in your React project:

```
REACT_APP_API_URL=http://localhost:8080
```

Then use it:

```javascript
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8080';
```

---

## Important Notes

1. ✅ **CORS is configured** - Backend allows requests from `http://localhost:3000`
2. ✅ **JWT Authentication** - Store token in localStorage and send in Authorization header
3. ✅ **Error Handling** - All APIs return proper error messages
4. ✅ **Swagger Documentation** - Available at `http://localhost:8080/swagger-ui.html`

---

## Testing Your Setup

1. Start backend: `mvn spring-boot:run`
2. Test API: `http://localhost:8080/swagger-ui.html`
3. Create React app and integrate using the examples above

Good luck with your React frontend! 🚀
