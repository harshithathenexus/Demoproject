# User Management System - Architecture & Flow Diagram

## 📋 Table of Contents
1. [System Overview](#system-overview)
2. [Architecture Diagram](#architecture-diagram)
3. [Technology Stack](#technology-stack)
4. [User Journey Flows](#user-journey-flows)
5. [API Endpoints](#api-endpoints)
6. [Authentication Flow](#authentication-flow)
7. [Database Schema](#database-schema)
8. [Security Architecture](#security-architecture)

---

## 1. System Overview

### Application Type
**Full-Stack User Management System** with JWT-based authentication and role-based access control.

### Key Features
- ✅ User Registration & Login
- ✅ JWT Token-based Authentication
- ✅ Role-Based Access Control (USER, ADMIN)
- ✅ CRUD Operations on Users
- ✅ Profile Management
- ✅ Admin-only User Deletion
- ✅ RESTful API Architecture
- ✅ Responsive React Frontend

---

## 2. Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                              │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           React Frontend (Port 3000)                      │   │
│  │  ┌────────┐  ┌────────┐  ┌─────────┐  ┌──────────┐      │   │
│  │  │ Login  │  │ Signup │  │ Profile │  │ UserList │      │   │
│  │  └────────┘  └────────┘  └─────────┘  └──────────┘      │   │
│  │                                                            │   │
│  │  ┌─────────────────────────────────────────────────┐     │   │
│  │  │     Axios API Service (HTTP Client)             │     │   │
│  │  │  - JWT Token Management                         │     │   │
│  │  │  - Request Interceptors                         │     │   │
│  │  │  - Error Handling                               │     │   │
│  │  └─────────────────────────────────────────────────┘     │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/HTTPS
                              │ REST API Calls
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                             │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │      Spring Boot Application (Port 8080)                 │   │
│  │                                                            │   │
│  │  ┌──────────────────────────────────────────────────┐    │   │
│  │  │          Security Layer                          │    │   │
│  │  │  ┌────────────────────────────────────────┐     │    │   │
│  │  │  │  JWT Authentication Filter             │     │    │   │
│  │  │  │  - Extracts JWT from Header            │     │    │   │
│  │  │  │  - Validates Token                     │     │    │   │
│  │  │  │  - Sets Authentication Context         │     │    │   │
│  │  │  └────────────────────────────────────────┘     │    │   │
│  │  │  ┌────────────────────────────────────────┐     │    │   │
│  │  │  │  CORS Configuration                    │     │    │   │
│  │  │  │  - Allows React App Origin             │     │    │   │
│  │  │  └────────────────────────────────────────┘     │    │   │
│  │  └──────────────────────────────────────────────────┘    │   │
│  │                                                            │   │
│  │  ┌──────────────────────────────────────────────────┐    │   │
│  │  │          REST Controllers                        │    │   │
│  │  │  ┌──────────────┐  ┌──────────────────────┐     │    │   │
│  │  │  │ AuthController│  │  UserController      │     │    │   │
│  │  │  │ - signup()   │  │  - getUser()         │     │    │   │
│  │  │  │ - login()    │  │  - getAllUsers()     │     │    │   │
│  │  │  │ - validate() │  │  - updateUser()      │     │    │   │
│  │  │  │              │  │  - deleteUser()      │     │    │   │
│  │  │  └──────────────┘  └──────────────────────┘     │    │   │
│  │  └──────────────────────────────────────────────────┘    │   │
│  │                                                            │   │
│  │  ┌──────────────────────────────────────────────────┐    │   │
│  │  │          Service Layer                           │    │   │
│  │  │  ┌──────────────┐  ┌──────────────────────┐     │    │   │
│  │  │  │  AuthService │  │   UserService        │     │    │   │
│  │  │  │  - signup()  │  │   - registerUser()   │     │    │   │
│  │  │  │  - login()   │  │   - getAllUsers()    │     │    │   │
│  │  │  │  - validate()│  │   - getUserById()    │     │    │   │
│  │  │  │              │  │   - updateUser()     │     │    │   │
│  │  │  │              │  │   - deleteUser()     │     │    │   │
│  │  │  └──────────────┘  └──────────────────────┘     │    │   │
│  │  └──────────────────────────────────────────────────┘    │   │
│  │                                                            │   │
│  │  ┌──────────────────────────────────────────────────┐    │   │
│  │  │          Repository Layer (JPA)                  │    │   │
│  │  │  ┌─────────────────────────────────────────┐     │    │   │
│  │  │  │      UserRepository                     │     │    │   │
│  │  │  │      - findByUsername()                 │     │    │   │
│  │  │  │      - findByEmail()                    │     │    │   │
│  │  │  │      - existsByUsername()               │     │    │   │
│  │  │  │      - existsByRole()                   │     │    │   │
│  │  │  └─────────────────────────────────────────┘     │    │   │
│  │  └──────────────────────────────────────────────────┘    │   │
│  │                                                            │   │
│  │  ┌──────────────────────────────────────────────────┐    │   │
│  │  │          Utilities                               │    │   │
│  │  │  - JwtTokenProvider                              │    │   │
│  │  │  - PasswordEncoder (BCrypt)                      │    │   │
│  │  │  - Exception Handlers                            │    │   │
│  │  └──────────────────────────────────────────────────┘    │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ JPA/Hibernate
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA LAYER                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           H2 In-Memory Database                          │   │
│  │                                                            │   │
│  │  ┌─────────────────────────────────────────────────┐     │   │
│  │  │              users Table                        │     │   │
│  │  │  - id (PK)                                      │     │   │
│  │  │  - username (UNIQUE)                            │     │   │
│  │  │  - email (UNIQUE)                               │     │   │
│  │  │  - password (ENCRYPTED)                         │     │   │
│  │  │  - first_name                                   │     │   │
│  │  │  - last_name                                    │     │   │
│  │  │  - phone_number                                 │     │   │
│  │  │  - role (USER/ADMIN)                            │     │   │
│  │  │  - is_active                                    │     │   │
│  │  │  - created_at                                   │     │   │
│  │  │  - updated_at                                   │     │   │
│  │  └─────────────────────────────────────────────────┘     │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Technology Stack

### Frontend
```
┌─────────────────────────────────┐
│   React 18                      │
│   - Functional Components       │
│   - Hooks (useState, useEffect) │
│   - Modern ES6+ JavaScript      │
├─────────────────────────────────┤
│   Axios                         │
│   - HTTP Client                 │
│   - Interceptors                │
│   - Token Management            │
├─────────────────────────────────┤
│   CSS3                          │
│   - Responsive Design           │
│   - Flexbox & Grid              │
│   - Animations                  │
└─────────────────────────────────┘
```

### Backend
```
┌─────────────────────────────────┐
│   Spring Boot 3.2.1             │
│   - Spring Web                  │
│   - Spring Security             │
│   - Spring Data JPA             │
│   - Spring Validation           │
├─────────────────────────────────┤
│   JWT (JJWT 0.12.3)            │
│   - Token Generation            │
│   - Token Validation            │
│   - Claims Extraction           │
├─────────────────────────────────┤
│   H2 Database                   │
│   - In-Memory                   │
│   - JPA/Hibernate               │
├─────────────────────────────────┤
│   Swagger/OpenAPI 3             │
│   - API Documentation           │
│   - Interactive Testing         │
├─────────────────────────────────┤
│   SLF4J + Logback              │
│   - Comprehensive Logging       │
└─────────────────────────────────┘
```

---

## 4. User Journey Flows

### 4.1 New User Signup Flow

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────────┐
│ User Opens Application  │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Sees Login Page         │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Clicks "Sign up here"   │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Signup Form Displayed               │
│ Fields:                             │
│ - First Name, Last Name             │
│ - Username, Email                   │
│ - Password, Confirm Password        │
│ - Phone Number (optional)           │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ User Fills Form         │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Validates Input         │
│ - Password Match?       │
│ - Valid Email?          │
│ - Required Fields?      │
└────┬────────────────────┘
     │
     ├─── Invalid ───┐
     │               ▼
     │         ┌──────────────┐
     │         │ Show Errors  │
     │         └──────┬───────┘
     │                │
     │                └──── (Back to Form)
     │
     ▼ Valid
┌─────────────────────────────────────┐
│ POST /api/auth/signup               │
│ Request Body:                       │
│ {                                   │
│   username, email, password,        │
│   firstName, lastName, phoneNumber  │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Backend Processing:                 │
│ 1. Check if username exists         │
│ 2. Check if email exists            │
│ 3. Encrypt password (BCrypt)        │
│ 4. Assign role = USER               │
│ 5. Save to database                 │
│ 6. Generate JWT token               │
└────┬────────────────────────────────┘
     │
     ├─── Error ───┐
     │             ▼
     │      ┌────────────────────┐
     │      │ 409 Conflict       │
     │      │ Username/Email     │
     │      │ Already Exists     │
     │      └────────┬───────────┘
     │               │
     │               └──── (Show Error)
     │
     ▼ Success
┌─────────────────────────────────────┐
│ Response 201 Created:               │
│ {                                   │
│   token: "eyJhbGc...",              │
│   type: "Bearer",                   │
│   expiresIn: 86400000,              │
│   user: { id, username, email,      │
│           role: "USER", ... }       │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Store Token in          │
│ localStorage            │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Redirect to User List   │
│ (Logged In)             │
└────┬────────────────────┘
     │
     ▼
┌──────┐
│ END  │
└──────┘
```

### 4.2 User Login Flow

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────────┐
│ User on Login Page      │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Login Form:                         │
│ - Username/Email                    │
│ - Password                          │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ User Enters Credentials │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ POST /api/auth/login                │
│ {                                   │
│   username: "john",                 │
│   password: "password123"           │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Backend Processing:                 │
│ 1. Find user by username/email      │
│ 2. Verify password (BCrypt)         │
│ 3. Check if account is active       │
│ 4. Generate JWT with role           │
└────┬────────────────────────────────┘
     │
     ├─── Invalid ───┐
     │               ▼
     │        ┌──────────────────┐
     │        │ 401 Unauthorized │
     │        │ Invalid          │
     │        │ Credentials      │
     │        └────────┬─────────┘
     │                 │
     │                 └──── (Show Error)
     │
     ▼ Valid
┌─────────────────────────────────────┐
│ Response 200 OK:                    │
│ {                                   │
│   token: "eyJhbGc...",              │
│   expiresIn: 86400000,              │
│   user: {                           │
│     id, username, email,            │
│     role: "USER" or "ADMIN"         │
│   }                                 │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Store Token & User      │
│ in localStorage         │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Set Authentication      │
│ State to true           │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Redirect to User List   │
└────┬────────────────────┘
     │
     ▼
┌──────┐
│ END  │
└──────┘
```

### 4.3 View All Users Flow

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────────┐
│ User Logged In          │
│ On User List Page       │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Component Loads                     │
│ useEffect() triggered               │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ GET /api/users/getAllUsers          │
│ Headers:                            │
│   Authorization: Bearer <token>     │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ JWT Filter Intercepts:              │
│ 1. Extract token from header        │
│ 2. Validate token                   │
│ 3. Extract username & role          │
│ 4. Load user details                │
│ 5. Set SecurityContext              │
└────┬────────────────────────────────┘
     │
     ├─── Invalid Token ───┐
     │                     ▼
     │              ┌──────────────┐
     │              │ 401/403      │
     │              │ Unauthorized │
     │              └──────┬───────┘
     │                     │
     │                     └──── (Redirect to Login)
     │
     ▼ Valid
┌─────────────────────────────────────┐
│ UserService.getAllUsers()           │
│ - Fetch all users from DB           │
│ - Convert to UserResponse DTOs      │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Response 200 OK:                    │
│ [                                   │
│   {                                 │
│     id: 1,                          │
│     username: "admin",              │
│     email: "admin@...",             │
│     role: "ADMIN",                  │
│     ...                             │
│   },                                │
│   { ... }                           │
│ ]                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Render User Table       │
│ - Display all users     │
│ - Show role badges      │
│ - Delete button         │
│   (if current user      │
│    is ADMIN)            │
└────┬────────────────────┘
     │
     ▼
┌──────┐
│ END  │
└──────┘
```

### 4.4 Delete User Flow (Admin Only)

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────────┐
│ Admin Logged In         │
│ On User List Page       │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Sees Delete Button      │
│ (role === "ADMIN")      │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Clicks Delete for       │
│ User ID: 5              │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Confirmation Dialog     │
│ "Are you sure?"         │
└────┬────────────────────┘
     │
     ├─── Cancel ───┐
     │              ▼
     │         (No Action)
     │
     ▼ Confirm
┌─────────────────────────────────────┐
│ DELETE /api/users/deleteUser?id=5   │
│ Headers:                            │
│   Authorization: Bearer <token>     │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ JWT Filter + Security Check:        │
│ 1. Validate token                   │
│ 2. Check if user has ADMIN role     │
│ 3. @PreAuthorize("hasRole('ADMIN')")│
└────┬────────────────────────────────┘
     │
     ├─── Not Admin ───┐
     │                 ▼
     │          ┌──────────────┐
     │          │ 403 Forbidden│
     │          │ Access Denied│
     │          └──────┬───────┘
     │                 │
     │                 └──── (Show Error)
     │
     ▼ Is Admin
┌─────────────────────────────────────┐
│ UserService.deleteUser(5):          │
│ 1. Find user by ID                  │
│ 2. Delete from database             │
└────┬────────────────────────────────┘
     │
     ├─── Not Found ───┐
     │                 ▼
     │          ┌──────────────┐
     │          │ 404 Not Found│
     │          └──────┬───────┘
     │                 │
     │                 └──── (Show Error)
     │
     ▼ Success
┌─────────────────────────────────────┐
│ Response 200 OK:                    │
│ {                                   │
│   message: "User account deleted    │
│             successfully"           │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Show Success Message    │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Refresh User List       │
│ (Re-fetch all users)    │
└────┬────────────────────┘
     │
     ▼
┌──────┐
│ END  │
└──────┘
```

### 4.5 Update Profile Flow

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ▼
┌─────────────────────────┐
│ User Logged In          │
│ Clicks "My Profile"     │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ GET /api/users/getUser              │
│ Headers: Authorization: Bearer ...  │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Display Profile         │
│ - View Mode             │
│ - User Details          │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ User Clicks             │
│ "Edit Profile"          │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Switch to Edit Mode     │
│ - Editable Form         │
│ - Pre-filled Data       │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ User Modifies:          │
│ - First Name            │
│ - Last Name             │
│ - Email                 │
│ - Phone Number          │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Clicks "Save Changes"   │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ PUT /api/users/updateUser           │
│ Headers: Authorization: Bearer ...  │
│ Body: {                             │
│   firstName: "Updated",             │
│   lastName: "Name",                 │
│   email: "new@email.com",           │
│   phoneNumber: "1234567890"         │
│ }                                   │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────┐
│ Backend Processing:                 │
│ 1. Get current user from token      │
│ 2. Validate new email (if changed)  │
│ 3. Check email doesn't exist        │
│ 4. Update user fields               │
│ 5. Save to database                 │
└────┬────────────────────────────────┘
     │
     ├─── Error ───┐
     │             ▼
     │      ┌────────────────┐
     │      │ 409 Conflict   │
     │      │ Email exists   │
     │      └────────┬───────┘
     │               │
     │               └──── (Show Error)
     │
     ▼ Success
┌─────────────────────────────────────┐
│ Response 200 OK:                    │
│ { Updated User Data }               │
└────┬────────────────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Update localStorage     │
│ Show Success Message    │
└────┬────────────────────┘
     │
     ▼
┌─────────────────────────┐
│ Switch to View Mode     │
│ Display Updated Data    │
└────┬────────────────────┘
     │
     ▼
┌──────┐
│ END  │
└──────┘
```

---

## 5. API Endpoints

### 5.1 Authentication APIs

#### POST /api/auth/signup
```
Purpose: Register a new user
Access: Public (No authentication)
Method: POST

Request:
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123",
  "firstName": "John",
  "lastName": "Doe",
  "phoneNumber": "+1234567890"
}

Response (201 Created):
{
  "token": "eyJhbGciOiJIUzI1NiJ9...",
  "type": "Bearer",
  "expiresIn": 86400000,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "firstName": "John",
    "lastName": "Doe",
    "phoneNumber": "+1234567890",
    "role": "USER",
    "createdAt": "2024-01-30T10:00:00",
    "updatedAt": "2024-01-30T10:00:00"
  }
}

Errors:
- 409 Conflict: Username or email already exists
- 400 Bad Request: Invalid input data
```

#### POST /api/auth/login
```
Purpose: Authenticate user and get JWT token
Access: Public
Method: POST

Request:
{
  "username": "john_doe",  // or email
  "password": "password123"
}

Response (200 OK):
{
  "token": "eyJhbGciOiJIUzI1NiJ9...",
  "type": "Bearer",
  "expiresIn": 86400000,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "role": "USER",
    ...
  }
}

Errors:
- 401 Unauthorized: Invalid credentials
- 401 Unauthorized: Account is inactive
```

#### GET /api/auth/validate
```
Purpose: Validate JWT token
Access: Requires valid JWT token
Method: GET

Headers:
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...

Response (200 OK):
{
  "valid": true
}

Errors:
- 401 Unauthorized: Invalid or expired token
```

### 5.2 User Management APIs

#### GET /api/users/getUser
```
Purpose: Get user details (by ID, username, or current user)
Access: Requires authentication
Method: GET

Options:
1. Get current user:
   GET /api/users/getUser

2. Get by ID:
   GET /api/users/getUser?id=1

3. Get by username:
   GET /api/users/getUser?username=john_doe

Headers:
Authorization: Bearer <token>

Response (200 OK):
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "phoneNumber": "+1234567890",
  "role": "USER",
  "createdAt": "2024-01-30T10:00:00",
  "updatedAt": "2024-01-30T10:00:00"
}

Errors:
- 401 Unauthorized: No valid token
- 404 Not Found: User not found
```

#### GET /api/users/getAllUsers
```
Purpose: Get list of all users
Access: Requires authentication
Method: GET

Headers:
Authorization: Bearer <token>

Response (200 OK):
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@usermgmt.com",
    "role": "ADMIN",
    ...
  },
  {
    "id": 2,
    "username": "john_doe",
    "role": "USER",
    ...
  }
]

Errors:
- 401 Unauthorized: No valid token
```

#### PUT /api/users/updateUser
```
Purpose: Update user details
Access: Requires authentication
Method: PUT

Options:
1. Update current user:
   PUT /api/users/updateUser

2. Update by ID (admin):
   PUT /api/users/updateUser?id=1

Headers:
Authorization: Bearer <token>

Request Body:
{
  "firstName": "Jane",
  "lastName": "Smith",
  "email": "jane@example.com",
  "phoneNumber": "+0987654321"
}

Response (200 OK):
{
  "id": 1,
  "username": "john_doe",
  "email": "jane@example.com",
  "firstName": "Jane",
  "lastName": "Smith",
  ...
}

Errors:
- 401 Unauthorized: No valid token
- 404 Not Found: User not found
- 409 Conflict: Email already exists
```

#### DELETE /api/users/deleteUser
```
Purpose: Delete user (ADMIN ONLY)
Access: Requires ADMIN role
Method: DELETE

URL:
DELETE /api/users/deleteUser?id=5

Headers:
Authorization: Bearer <admin-token>

Response (200 OK):
{
  "message": "User account deleted successfully"
}

Errors:
- 401 Unauthorized: No valid token
- 403 Forbidden: User is not ADMIN
- 404 Not Found: User not found
```

---

## 6. Authentication Flow

### 6.1 JWT Token Generation & Validation

```
┌─────────────────────────────────────────────────────────────────┐
│                    JWT TOKEN LIFECYCLE                           │
└─────────────────────────────────────────────────────────────────┘

STEP 1: TOKEN GENERATION (Login/Signup)
────────────────────────────────────────
┌─────────────────┐
│ User Credentials│
│ (username/pwd)  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Authenticate User               │
│ - Verify password (BCrypt)      │
│ - Load user details & role      │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ JwtTokenProvider.generateToken()│
│                                 │
│ Payload:                        │
│ {                               │
│   sub: "john_doe",              │
│   userId: 1,                    │
│   iat: 1704000000,              │
│   exp: 1704086400               │
│ }                               │
│                                 │
│ Algorithm: HS256                │
│ Secret: (from config)           │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ JWT Token (Base64 Encoded)      │
│                                 │
│ eyJhbGciOiJIUzI1NiJ9.           │
│ eyJzdWIiOiJqb2huX2RvZSI...     │
│ .SflKxwRJSMeKKF2QT4fwpMeJf36   │
│                                 │
│ [Header].[Payload].[Signature]  │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Send to Frontend                │
│ User stores in localStorage     │
└─────────────────────────────────┘


STEP 2: TOKEN USAGE (API Requests)
────────────────────────────────────
┌─────────────────────────────────┐
│ API Request                     │
│ GET /api/users/getAllUsers      │
│                                 │
│ Headers:                        │
│ Authorization: Bearer eyJhbG... │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ JwtAuthenticationFilter         │
│ (Intercepts every request)      │
│                                 │
│ 1. Extract token from header    │
│    (Remove "Bearer " prefix)    │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ JwtTokenProvider.validateToken()│
│                                 │
│ Checks:                         │
│ - Signature valid?              │
│ - Token expired?                │
│ - Format correct?               │
└────────┬────────────────────────┘
         │
         ├─── Invalid ───┐
         │               ▼
         │        ┌──────────────┐
         │        │ Log error    │
         │        │ Continue     │
         │        │ (no auth)    │
         │        └──────────────┘
         │
         ▼ Valid
┌─────────────────────────────────┐
│ Extract Username from Token     │
│ JwtTokenProvider.               │
│   getUsernameFromToken()        │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Load UserDetails                │
│ UserDetailsService.             │
│   loadUserByUsername()          │
│                                 │
│ Returns:                        │
│ - Username                      │
│ - Encrypted password            │
│ - Authorities: [ROLE_USER] or   │
│                [ROLE_ADMIN]     │
│ - Account status                │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Create Authentication Object    │
│ UsernamePasswordAuthentication  │
│ Token                           │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Set in SecurityContext          │
│ SecurityContextHolder           │
│   .getContext()                 │
│   .setAuthentication()          │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Continue Filter Chain           │
│ Request proceeds to controller  │
└─────────────────────────────────┘


STEP 3: AUTHORIZATION CHECK
────────────────────────────
┌─────────────────────────────────┐
│ @PreAuthorize("hasRole('ADMIN')")│
│ Annotation on Controller Method │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│ Check Current Authentication    │
│ Does user have ROLE_ADMIN?      │
└────────┬────────────────────────┘
         │
         ├─── No ───┐
         │          ▼
         │   ┌────────────────┐
         │   │ 403 Forbidden  │
         │   │ Access Denied  │
         │   └────────────────┘
         │
         ▼ Yes
┌─────────────────────────────────┐
│ Execute Controller Method       │
│ (e.g., deleteUser)              │
└─────────────────────────────────┘
```

---

## 7. Database Schema

### 7.1 Users Table

```sql
CREATE TABLE users (
    id              BIGINT AUTO_INCREMENT PRIMARY KEY,
    username        VARCHAR(50) NOT NULL UNIQUE,
    email           VARCHAR(100) NOT NULL UNIQUE,
    password        VARCHAR(255) NOT NULL,
    first_name      VARCHAR(50),
    last_name       VARCHAR(50),
    phone_number    VARCHAR(20),
    role            VARCHAR(20) NOT NULL DEFAULT 'USER',
    is_active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMP NOT NULL,
    updated_at      TIMESTAMP NOT NULL,

    CONSTRAINT chk_role CHECK (role IN ('USER', 'ADMIN'))
);

-- Indexes
CREATE INDEX idx_username ON users(username);
CREATE INDEX idx_email ON users(email);
CREATE INDEX idx_role ON users(role);
```

### 7.2 Entity Relationships

```
┌──────────────────────────────────────┐
│            users                     │
├──────────────────────────────────────┤
│ PK id (BIGINT)                       │
│ UK username (VARCHAR)                │
│ UK email (VARCHAR)                   │
│    password (VARCHAR) - Encrypted    │
│    first_name (VARCHAR)              │
│    last_name (VARCHAR)               │
│    phone_number (VARCHAR)            │
│    role (ENUM: USER, ADMIN)          │
│    is_active (BOOLEAN)               │
│    created_at (TIMESTAMP)            │
│    updated_at (TIMESTAMP)            │
└──────────────────────────────────────┘

Sample Data:
┌────┬──────────┬────────────────────┬──────────┬────────┐
│ id │ username │ email              │ role     │ active │
├────┼──────────┼────────────────────┼──────────┼────────┤
│ 1  │ admin    │ admin@usermgmt.com │ ADMIN    │ true   │
│ 2  │ john_doe │ john@example.com   │ USER     │ true   │
│ 3  │ jane_doe │ jane@example.com   │ USER     │ true   │
└────┴──────────┴────────────────────┴──────────┴────────┘
```

---

## 8. Security Architecture

### 8.1 Security Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                     SECURITY LAYERS                              │
└─────────────────────────────────────────────────────────────────┘

Layer 1: CORS Protection
────────────────────────
┌─────────────────────────────────────┐
│ CorsConfiguration                   │
│ - Allowed Origins:                  │
│   • http://localhost:3000 (React)   │
│   • http://localhost:5173 (Vite)    │
│ - Allowed Methods:                  │
│   • GET, POST, PUT, DELETE, OPTIONS │
│ - Allowed Headers: *                │
│ - Allow Credentials: true           │
└─────────────────────────────────────┘

Layer 2: CSRF Protection
─────────────────────────
┌─────────────────────────────────────┐
│ CSRF Disabled                       │
│ (Using JWT, stateless)              │
└─────────────────────────────────────┘

Layer 3: Authentication Filter
───────────────────────────────
┌─────────────────────────────────────┐
│ JwtAuthenticationFilter             │
│ (Runs before every request)         │
│                                     │
│ 1. Extract JWT from Authorization   │
│ 2. Validate token signature         │
│ 3. Check expiration                 │
│ 4. Load user details                │
│ 5. Set SecurityContext              │
└─────────────────────────────────────┘

Layer 4: URL Security
──────────────────────
┌─────────────────────────────────────┐
│ HttpSecurity Configuration          │
│                                     │
│ Public Endpoints (permitAll):       │
│ • /api/auth/**                      │
│ • /swagger-ui/**                    │
│ • /v3/api-docs/**                   │
│ • /h2-console/**                    │
│                                     │
│ Protected Endpoints (authenticated):│
│ • /api/users/**                     │
└─────────────────────────────────────┘

Layer 5: Method Security
─────────────────────────
┌─────────────────────────────────────┐
│ @PreAuthorize Annotations           │
│                                     │
│ Delete User:                        │
│ @PreAuthorize("hasRole('ADMIN')")   │
│                                     │
│ Checks user's granted authorities   │
│ before method execution             │
└─────────────────────────────────────┘

Layer 6: Password Encryption
─────────────────────────────
┌─────────────────────────────────────┐
│ BCryptPasswordEncoder               │
│ - Strength: 12 rounds               │
│ - Salt: Auto-generated              │
│ - One-way hashing                   │
│                                     │
│ Example:                            │
│ "password123" →                     │
│ "$2a$12$KIFxS0..."                  │
└─────────────────────────────────────┘

Layer 7: Input Validation
──────────────────────────
┌─────────────────────────────────────┐
│ Jakarta Validation (@Valid)         │
│                                     │
│ Example constraints:                │
│ • @NotBlank on username             │
│ • @Email on email                   │
│ • @Size(min=6) on password          │
│                                     │
│ Automatic validation before         │
│ controller method execution         │
└─────────────────────────────────────┘
```

### 8.2 Role-Based Access Matrix

```
┌────────────────────┬──────────┬──────────┐
│      Endpoint      │   USER   │  ADMIN   │
├────────────────────┼──────────┼──────────┤
│ POST /signup       │    ✅    │    ✅    │
│ POST /login        │    ✅    │    ✅    │
│ GET /validate      │    ✅    │    ✅    │
├────────────────────┼──────────┼──────────┤
│ GET /getUser       │    ✅    │    ✅    │
│ GET /getAllUsers   │    ✅    │    ✅    │
│ PUT /updateUser    │    ✅*   │    ✅    │
│ DELETE /deleteUser │    ❌    │    ✅    │
└────────────────────┴──────────┴──────────┘

* USER can only update their own profile
  ADMIN can update any user
```

---

## 9. Error Handling

### Global Exception Handler

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXCEPTION HANDLING FLOW                       │
└─────────────────────────────────────────────────────────────────┘

Any Exception Thrown
         │
         ▼
┌─────────────────────────────────┐
│ @ControllerAdvice               │
│ GlobalExceptionHandler          │
└────────┬────────────────────────┘
         │
         ├─── UserNotFoundException
         │           ▼
         │    ┌──────────────────┐
         │    │ 404 Not Found    │
         │    │ {                │
         │    │   timestamp,     │
         │    │   status: 404,   │
         │    │   error,         │
         │    │   message        │
         │    │ }                │
         │    └──────────────────┘
         │
         ├─── UserAlreadyExistsException
         │           ▼
         │    ┌──────────────────┐
         │    │ 409 Conflict     │
         │    └──────────────────┘
         │
         ├─── InvalidCredentialsException
         │           ▼
         │    ┌──────────────────┐
         │    │ 401 Unauthorized │
         │    └──────────────────┘
         │
         ├─── MethodArgumentNotValidException
         │           ▼
         │    ┌──────────────────┐
         │    │ 400 Bad Request  │
         │    │ {                │
         │    │   errors: {      │
         │    │     field: msg   │
         │    │   }              │
         │    │ }                │
         │    └──────────────────┘
         │
         └─── Any Other Exception
                     ▼
              ┌──────────────────┐
              │ 500 Internal     │
              │ Server Error     │
              └──────────────────┘
```

---

## 10. Deployment Architecture

### Development Environment

```
┌─────────────────────────────────────────────────────────────────┐
│                   DEVELOPMENT SETUP                              │
└─────────────────────────────────────────────────────────────────┘

Frontend (React)              Backend (Spring Boot)
localhost:3000                localhost:8080
     │                              │
     │ HTTP Requests                │
     │──────────────────────────────▶│
     │                              │
     │         Responses            │
     │◀──────────────────────────────│
     │                              │
     │                              ▼
     │                        ┌───────────┐
     │                        │ H2 Memory │
     │                        │ Database  │
     │                        └───────────┘
     │
     │ Additional Tools:
     │
     ├──▶ Swagger UI (localhost:8080/swagger-ui.html)
     │
     └──▶ H2 Console (localhost:8080/h2-console)
```

### Production Architecture (Suggested)

```
┌─────────────────────────────────────────────────────────────────┐
│                   PRODUCTION ARCHITECTURE                        │
└─────────────────────────────────────────────────────────────────┘

                    [Internet]
                        │
                        ▼
              ┌──────────────────┐
              │  Load Balancer   │
              │   (nginx/AWS)    │
              └────────┬─────────┘
                       │
          ┌────────────┴────────────┐
          │                         │
          ▼                         ▼
┌──────────────────┐      ┌──────────────────┐
│  Frontend        │      │  Backend         │
│  (Static Host)   │      │  (App Server)    │
│  - S3/Netlify    │      │  - EC2/Heroku    │
│  - CloudFront    │      │  - Docker        │
└──────────────────┘      └────────┬─────────┘
                                   │
                                   ▼
                          ┌──────────────────┐
                          │  Database        │
                          │  - PostgreSQL    │
                          │  - MySQL         │
                          │  - RDS           │
                          └──────────────────┘
```

---

## 11. Logging Architecture

### Log Levels

```
┌────────────┬──────────────────────────────────────┐
│ Log Level  │ Usage                                │
├────────────┼──────────────────────────────────────┤
│ DEBUG      │ Spring Security details              │
│            │ Hibernate SQL queries                │
├────────────┼──────────────────────────────────────┤
│ INFO       │ API operations (START/END)           │
│            │ User actions                         │
│            │ JWT token generation                 │
├────────────┼──────────────────────────────────────┤
│ WARN       │ Authentication failures              │
│            │ Token validation issues              │
├────────────┼──────────────────────────────────────┤
│ ERROR      │ Exception stack traces               │
│            │ Database errors                      │
│            │ Security violations                  │
└────────────┴──────────────────────────────────────┘

Example Log Output:
───────────────────
INFO  - === POST /api/auth/login - START ===
INFO  - Login attempt for username/email: john_doe
INFO  - SERVICE: User found - ID: 2, Active: true
INFO  - SERVICE: Login successful - JWT generated
INFO  - Login successful for user: john_doe
INFO  - === POST /api/auth/login - END ===
```

---

## 12. Performance Considerations

### Caching Strategy
- JWT tokens valid for 24 hours
- Frontend caches user data in localStorage
- No server-side sessions (stateless)

### Database Optimization
- Indexes on username, email, role
- Lazy loading for related entities
- Connection pooling (HikariCP)

### Security vs Performance
- BCrypt rounds: 12 (balance security/speed)
- JWT signature: HS256 (fast, symmetric)
- Token size: ~300-500 bytes

---

## 🎯 End of Architecture Document

**Document Version:** 1.0
**Last Updated:** 2024-01-30
**Author:** System Generated
**Contact:** support@usermgmt.com

---
