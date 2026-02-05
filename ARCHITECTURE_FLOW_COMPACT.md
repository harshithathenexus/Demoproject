# 🏗️ User Management System - Architecture Guide

---

## 📐 **SYSTEM ARCHITECTURE** (1-Page Overview)

```
┌─────────────────────────────────────────────────────────────────────┐
│                        🌐 CLIENT LAYER                              │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  React 18 App (Port 3000)                                    │  │
│  │  • Components: Login, Signup, UserList, UserProfile          │  │
│  │  • State: localStorage (JWT token, user data)                │  │
│  │  • HTTP Client: Axios with JWT interceptor                   │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                              ↕️ HTTPS/REST
┌─────────────────────────────────────────────────────────────────────┐
│                    ⚙️  APPLICATION LAYER (Spring Boot)              │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  🔐 Security Layer                                         │    │
│  │  • JWT Filter → Validates token → Sets SecurityContext    │    │
│  │  • CORS Config → Allows React origins                     │    │
│  └────────────────────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  🎯 Controllers (Port 8080)                                │    │
│  │  • AuthController: /api/auth/signup, /login, /validate     │    │
│  │  • UserController: /api/users/* (CRUD operations)          │    │
│  └────────────────────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  💼 Services                                               │    │
│  │  • AuthService: JWT generation, password validation       │    │
│  │  • UserService: Business logic, role checks               │    │
│  └────────────────────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  📦 Repositories (JPA)                                     │    │
│  │  • UserRepository: Database operations                     │    │
│  └────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
                              ↕️ JDBC
┌─────────────────────────────────────────────────────────────────────┐
│                      💾 DATA LAYER                                  │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  H2 Database (In-Memory)                                   │    │
│  │  • Table: users (id, username, email, password, role...)   │    │
│  │  • Roles: ADMIN, USER                                      │    │
│  │  • Default Admin: admin/admin123                           │    │
│  └────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘

🔑 KEY TECHNOLOGIES:
Backend: Spring Boot 3.2.1 | Spring Security | JWT (JJWT 0.12.3) | JPA/Hibernate | H2
Frontend: React 18 | Axios | CSS3 (Responsive)
Security: BCrypt (12 rounds) | Role-Based Access Control | Stateless JWT
```

---

## 🎨 **FLOW DIAGRAMS WITH COLOR CODES**

### **Legend:**
- 🟢 **GREEN** = Success path
- 🔵 **BLUE** = User input/action
- 🟡 **YELLOW** = Validation/Check
- 🔴 **RED** = Error/Failure path
- 🟣 **PURPLE** = Database operation
- 🟠 **ORANGE** = Authentication/Security

---

## 🔐 **Flow 1: User Signup**

```
🔵 START → User fills signup form (username, email, password, firstName, lastName, phone)
    ↓
🔵 User clicks "Sign Up"
    ↓
🟡 Frontend validates: password confirmation matches
    ↓           ↓ NO
    ↓        🔴 Show error "Passwords don't match"
    ↓ YES
🟠 POST /api/auth/signup → Backend receives request
    ↓
🟡 Validate: username & email unique?
    ↓           ↓ NO
    ↓        🔴 Return 400 "Username/Email already exists"
    ↓ YES
🟣 Hash password (BCrypt 12 rounds)
    ↓
🟣 Create User entity: role=USER, isActive=true
    ↓
🟣 Save to database
    ↓
🟢 Return 201 Created: "User registered successfully"
    ↓
🟢 END → Redirect to login page
```

---

## 🔑 **Flow 2: User Login & JWT Generation**

```
🔵 START → User enters username/email + password
    ↓
🔵 User clicks "Login"
    ↓
🟠 POST /api/auth/login → Backend receives credentials
    ↓
🟡 Find user by username/email
    ↓           ↓ NOT FOUND
    ↓        🔴 Return 401 "Invalid credentials"
    ↓ FOUND
🟡 Compare passwords using BCrypt
    ↓           ↓ MISMATCH
    ↓        🔴 Return 401 "Invalid credentials"
    ↓ MATCH
🟡 Check user.isActive == true?
    ↓           ↓ NO
    ↓        🔴 Return 403 "User account is inactive"
    ↓ YES
🟠 Generate JWT token:
    ├─ Subject: username
    ├─ Claim: userId
    ├─ Claim: role (USER/ADMIN)
    └─ Expiration: 24 hours
    ↓
🟢 Return 200 OK:
    {
      "token": "eyJhbGciOi...",
      "user": {
        "id": 1,
        "username": "john",
        "role": "USER",
        ...
      }
    }
    ↓
🟢 Frontend stores token in localStorage
    ↓
🟢 END → Redirect to user list page
```

---

## 👥 **Flow 3: View All Users (Protected Endpoint)**

```
🔵 START → User clicks "Users" navigation
    ↓
🟠 GET /api/users/getAllUsers
    ├─ Header: Authorization: Bearer <token>
    ↓
🟡 JWT Filter intercepts request
    ↓
🟡 Extract token from header
    ↓           ↓ NO TOKEN
    ↓        🔴 Return 401 Unauthorized
    ↓ TOKEN PRESENT
🟡 Validate token signature & expiration
    ↓           ↓ INVALID/EXPIRED
    ↓        🔴 Return 401 Unauthorized
    ↓ VALID
🟠 Extract username & role from token
    ↓
🟠 Set SecurityContext with authorities: ROLE_USER or ROLE_ADMIN
    ↓
🟡 Check user authentication
    ↓           ↓ NOT AUTHENTICATED
    ↓        🔴 Return 403 Forbidden
    ↓ AUTHENTICATED
🟣 UserService.getAllUsers() → Database query
    ↓
🟣 Fetch all users from database
    ↓
🟢 Convert entities to UserResponse DTOs (includes role field)
    ↓
🟢 Return 200 OK: List<UserResponse>
    ↓
🟢 Frontend displays users in table
    ├─ If role=ADMIN: Show delete buttons ✅
    └─ If role=USER: Hide delete buttons ❌
    ↓
🟢 END
```

---

## 🗑️ **Flow 4: Delete User (Admin Only)**

```
🔵 START → Admin clicks delete button for user ID=5
    ↓
🔵 Confirm dialog: "Are you sure?"
    ↓           ↓ NO
    ↓        🟢 Cancel operation
    ↓ YES
🟠 DELETE /api/users/deleteUser?id=5
    ├─ Header: Authorization: Bearer <admin-token>
    ↓
🟡 JWT Filter validates token → VALID
    ↓
🟠 SecurityContext set with ROLE_ADMIN
    ↓
🟡 @PreAuthorize("hasRole('ADMIN')") checks role
    ↓           ↓ NOT ADMIN
    ↓        🔴 Return 403 "Access Denied - Admin only"
    ↓ IS ADMIN ✅
🟡 Validate userId parameter present
    ↓           ↓ MISSING
    ↓        🔴 Return 400 "User ID required"
    ↓ PRESENT
🟣 UserService.deleteUser(5) → Find user
    ↓           ↓ NOT FOUND
    ↓        🔴 Return 404 "User not found"
    ↓ FOUND
🟣 Delete user from database
    ↓
🟢 Return 200 OK: "User deleted successfully"
    ↓
🟢 Frontend refreshes user list
    ↓
🟢 END
```

---

## ✏️ **Flow 5: Update Profile**

```
🔵 START → User edits profile (firstName, lastName, email, phone)
    ↓
🔵 User clicks "Save Changes"
    ↓
🟡 Frontend validates: email format, phone format
    ↓           ↓ INVALID
    ↓        🔴 Show validation errors
    ↓ VALID
🟠 PUT /api/users/updateUser
    ├─ Header: Authorization: Bearer <token>
    ├─ Body: { id: 3, firstName: "John", lastName: "Doe", ... }
    ↓
🟡 JWT Filter validates token → VALID
    ↓
🟠 Extract authenticated username from SecurityContext
    ↓
🟡 Check: Is user updating their own profile OR is ADMIN?
    ↓           ↓ NO (trying to update another user as non-admin)
    ↓        🔴 Return 403 "Cannot update other user's profile"
    ↓ YES ✅
🟡 Check if email changed: Is new email unique?
    ↓           ↓ DUPLICATE
    ↓        🔴 Return 400 "Email already in use"
    ↓ UNIQUE
🟣 Update user entity in database
    ↓
🟣 Save changes
    ↓
🟢 Return 200 OK: Updated UserResponse
    ↓
🟢 Frontend updates displayed user info
    ↓
🟢 END → Show success message
```

---

## 🔒 **JWT TOKEN LIFECYCLE**

```
┌─────────────────────────────────────────────────────────────┐
│  🟠 TOKEN GENERATION (at Login)                             │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header:                                              │  │
│  │  { "alg": "HS512", "typ": "JWT" }                     │  │
│  │                                                        │  │
│  │  Payload:                                             │  │
│  │  {                                                     │  │
│  │    "sub": "john",          ← username                 │  │
│  │    "userId": 1,            ← user ID                  │  │
│  │    "role": "ADMIN",        ← user role                │  │
│  │    "iat": 1706623200,      ← issued at                │  │
│  │    "exp": 1706709600       ← expires (24h later)      │  │
│  │  }                                                     │  │
│  │                                                        │  │
│  │  Signature:                                           │  │
│  │  HMACSHA512(base64(header) + "." + base64(payload),   │  │
│  │              secret_key)                              │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  🟢 TOKEN STORAGE (Frontend)                                │
│  localStorage.setItem('token', 'eyJhbGci...')               │
│  localStorage.setItem('user', JSON.stringify(userObj))      │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  🟠 TOKEN USAGE (Every API Call)                            │
│  Request Header:                                            │
│  Authorization: Bearer eyJhbGciOiJIUzUxMiJ9.eyJzdWI...     │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  🟡 TOKEN VALIDATION (Backend Filter)                       │
│  1. Extract token from "Bearer " prefix                     │
│  2. Verify signature using secret key                       │
│  3. Check expiration time                                   │
│  4. Extract claims (username, role)                         │
│  5. Load user details from database                         │
│  6. Set Spring SecurityContext                              │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  🔴 TOKEN EXPIRATION/INVALIDATION                           │
│  • After 24 hours → Token expires → 401 Unauthorized        │
│  • User logs out → Frontend clears localStorage             │
│  • Next request without token → Redirected to login         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🗄️ **DATABASE SCHEMA**

```sql
CREATE TABLE users (
    -- Primary Key
    id              BIGINT AUTO_INCREMENT PRIMARY KEY,

    -- Authentication
    username        VARCHAR(50)  UNIQUE NOT NULL,
    email           VARCHAR(100) UNIQUE NOT NULL,
    password        VARCHAR(255) NOT NULL,  -- BCrypt hash

    -- Profile
    first_name      VARCHAR(50),
    last_name       VARCHAR(50),
    phone_number    VARCHAR(15),

    -- Authorization
    role            VARCHAR(20) DEFAULT 'USER' NOT NULL,  -- 'USER' or 'ADMIN'
    is_active       BOOLEAN DEFAULT TRUE,

    -- Audit
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Default Admin User (Auto-created on startup)
INSERT INTO users VALUES (
    1, 'admin', 'admin@usermgmt.com',
    '$2a$12$hashedPasswordHere',  -- BCrypt hash of 'admin123'
    'System', 'Administrator', '0000000000',
    'ADMIN', TRUE, NOW(), NOW()
);
```

---

## 🛡️ **SECURITY LAYERS**

```
Layer 1: 🟠 CORS Protection
         └─ Only allows: localhost:3000, localhost:5173

Layer 2: 🟠 JWT Authentication
         └─ All endpoints (except signup/login) require valid JWT

Layer 3: 🟠 Token Validation
         ├─ Signature check
         ├─ Expiration check (24 hours)
         └─ Username extraction

Layer 4: 🟡 Spring Security Context
         └─ Sets authenticated user with authorities

Layer 5: 🟡 Method-Level Authorization
         └─ @PreAuthorize("hasRole('ADMIN')") on delete endpoint

Layer 6: 🟣 Password Encryption
         └─ BCrypt with 12 rounds (one-way hash)

Layer 7: 🟢 Input Validation
         └─ @Valid annotations, unique constraints
```

---

## 📡 **API REFERENCE** (Quick Guide)

| Endpoint | Method | Auth | Role | Description |
|----------|--------|------|------|-------------|
| `/api/auth/signup` | POST | ❌ No | - | Register new user (role=USER) |
| `/api/auth/login` | POST | ❌ No | - | Login & get JWT token |
| `/api/auth/validate` | GET | ✅ Yes | - | Validate current token |
| `/api/users/getAllUsers` | GET | ✅ Yes | - | Get all users |
| `/api/users/getUser` | GET | ✅ Yes | - | Get user by id or username |
| `/api/users/updateUser` | PUT | ✅ Yes | - | Update user (own profile) |
| `/api/users/deleteUser` | DELETE | ✅ Yes | 🔴 ADMIN | Delete any user |
| `/h2-console` | - | ❌ No | - | Database console (dev only) |
| `/swagger-ui.html` | - | ❌ No | - | API documentation |

---

## 🚀 **DEPLOYMENT ARCHITECTURE**

```
DEVELOPMENT:
┌────────────┐         ┌─────────────────────┐
│  React Dev │ :3000   │  Spring Boot        │ :8080
│  Server    │────────▶│  with H2 Database   │
│            │  REST   │  (In-Memory)        │
└────────────┘         └─────────────────────┘

PRODUCTION:
┌──────────────────────────────────────────────────────┐
│  Nginx Reverse Proxy :80/:443                        │
│  ├─ /     → React Build (Static Files)               │
│  └─ /api/ → Spring Boot Backend                      │
└──────────────────────────────────────────────────────┘
                    ↓
        ┌───────────────────────┐
        │  Spring Boot App      │
        │  ├─ JWT Auth          │
        │  └─ REST APIs         │
        └───────────────────────┘
                    ↓
        ┌───────────────────────┐
        │  MySQL/PostgreSQL     │
        │  (Persistent Database)│
        └───────────────────────┘
```

---

## 🎯 **ROLE-BASED ACCESS MATRIX**

| Operation | 🔵 Anonymous | 🟢 USER | 🟠 ADMIN |
|-----------|--------------|---------|----------|
| Signup | ✅ Yes | ✅ Yes | ✅ Yes |
| Login | ✅ Yes | ✅ Yes | ✅ Yes |
| View All Users | ❌ No | ✅ Yes | ✅ Yes |
| View Own Profile | ❌ No | ✅ Yes | ✅ Yes |
| Update Own Profile | ❌ No | ✅ Yes | ✅ Yes |
| Update Any Profile | ❌ No | ❌ No | ✅ Yes |
| Delete User | ❌ No | ❌ No | ✅ Yes |
| Access H2 Console | ✅ Yes* | ✅ Yes* | ✅ Yes* |
| Access Swagger | ✅ Yes | ✅ Yes | ✅ Yes |

*Dev environment only

---

## 📊 **ERROR HANDLING SUMMARY**

| Status | Color | Meaning | Common Causes |
|--------|-------|---------|---------------|
| 200 | 🟢 | Success | Operation completed |
| 201 | 🟢 | Created | User registered |
| 400 | 🔴 | Bad Request | Invalid input, duplicate email |
| 401 | 🔴 | Unauthorized | Invalid/expired token |
| 403 | 🔴 | Forbidden | Non-admin trying to delete |
| 404 | 🔴 | Not Found | User doesn't exist |
| 500 | 🔴 | Server Error | Database error, bug |

---

**🎉 End of Architecture Guide** (10 Pages)

Default Admin: **username:** `admin` | **password:** `admin123`
