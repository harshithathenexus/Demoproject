# 🏗️ User Management System - Simple Architecture Guide

---

## 📐 SYSTEM ARCHITECTURE (Page 1)

### **3-Layer Architecture**

```
┌─────────────────────────────────────────────────────┐
│               REACT FRONTEND (Port 3000)            │
│  Components: Login, Signup, UserList, UserProfile   │
└─────────────────────────────────────────────────────┘
                      ↕️ REST API
┌─────────────────────────────────────────────────────┐
│          SPRING BOOT BACKEND (Port 8080)            │
│  • JWT Authentication                               │
│  • Controllers → Services → Repositories            │
│  • Role-Based Access (USER, ADMIN)                  │
└─────────────────────────────────────────────────────┘
                      ↕️ JDBC
┌─────────────────────────────────────────────────────┐
│              H2 DATABASE (In-Memory)                │
│  Table: users                                       │
│  Default Admin: admin / admin123                    │
└─────────────────────────────────────────────────────┘
```

### **Key Technologies**
- **Frontend:** React 18, Axios, CSS3
- **Backend:** Spring Boot 3.2.1, Spring Security, JWT
- **Database:** H2 (Dev), JPA/Hibernate
- **Security:** BCrypt passwords, Role-based access

---

## 🎨 COLOR LEGEND

| Color | Meaning | Used For |
|-------|---------|----------|
| 🟢 GREEN | Success | Successful operations |
| 🔵 BLUE | Action | User actions/inputs |
| 🟡 YELLOW | Check | Validations/decisions |
| 🔴 RED | Error | Failures/errors |
| 🟣 PURPLE | Database | DB operations |
| 🟠 ORANGE | Security | Auth/authorization |

---

## 📋 FLOW DIAGRAM 1: USER SIGNUP

| Step | Action | Result |
|------|--------|--------|
| 🔵 **1** | User fills signup form | Form data collected |
| 🔵 **2** | Click "Sign Up" button | Submit to backend |
| 🟡 **3** | Validate: passwords match? | If NO → 🔴 Show error |
| 🟠 **4** | POST /api/auth/signup | Send to server |
| 🟡 **5** | Check: username/email unique? | If NO → 🔴 "Already exists" |
| 🟣 **6** | Hash password with BCrypt | Secure password |
| 🟣 **7** | Save user (role=USER) | Store in database |
| 🟢 **8** | Return success message | "User registered" |
| 🟢 **9** | Redirect to login page | Done! |

**Quick Summary:** User fills form → Validate → Hash password → Save to DB → Redirect to login

---

## 📋 FLOW DIAGRAM 2: USER LOGIN

| Step | Action | Result |
|------|--------|--------|
| 🔵 **1** | User enters username + password | Credentials collected |
| 🔵 **2** | Click "Login" button | Submit to backend |
| 🟠 **3** | POST /api/auth/login | Send credentials |
| 🟡 **4** | Find user in database | If NOT FOUND → 🔴 "Invalid credentials" |
| 🟡 **5** | Compare passwords (BCrypt) | If WRONG → 🔴 "Invalid credentials" |
| 🟡 **6** | Check account active? | If NO → 🔴 "Account inactive" |
| 🟠 **7** | Generate JWT token (24h) | Token created |
| 🟢 **8** | Return token + user info | Login success |
| 🟢 **9** | Store token in localStorage | Save for future requests |
| 🟢 **10** | Redirect to user list | Done! |

**Quick Summary:** Enter credentials → Validate → Generate JWT → Store token → Redirect to dashboard

---

## 📋 FLOW DIAGRAM 3: VIEW ALL USERS

| Step | Action | Result |
|------|--------|--------|
| 🔵 **1** | User clicks "Users" menu | Navigate to users page |
| 🟠 **2** | GET /api/users/getAllUsers | Request with JWT token |
| 🟡 **3** | Check JWT token present? | If NO → 🔴 401 Unauthorized |
| 🟡 **4** | Validate token signature | If INVALID → 🔴 401 Unauthorized |
| 🟡 **5** | Check token expired? | If YES → 🔴 401 Unauthorized |
| 🟠 **6** | Extract username & role | Get user info from token |
| 🟣 **7** | Fetch all users from DB | Query database |
| 🟢 **8** | Return list of users | Send data to frontend |
| 🟢 **9** | Display in table | Show users |
| 🟢 **10** | Show delete button if ADMIN | Admin sees delete option |

**Quick Summary:** Click users → Validate JWT → Fetch from DB → Display table

---

## 📋 FLOW DIAGRAM 4: DELETE USER (Admin Only)

| Step | Action | Result |
|------|--------|--------|
| 🔵 **1** | Admin clicks delete button | Select user to delete |
| 🔵 **2** | Confirm deletion dialog | Click "Yes" to confirm |
| 🟠 **3** | DELETE /api/users/deleteUser?id=5 | Request with JWT |
| 🟡 **4** | Validate JWT token | If INVALID → 🔴 401 |
| 🟡 **5** | Check user role = ADMIN? | If NO → 🔴 403 "Access Denied" |
| 🟡 **6** | Check user ID provided? | If NO → 🔴 400 "ID required" |
| 🟣 **7** | Find user in database | If NOT FOUND → 🔴 404 |
| 🟣 **8** | Delete user from DB | Remove from database |
| 🟢 **9** | Return success message | "User deleted" |
| 🟢 **10** | Refresh user list | Update table |

**Quick Summary:** Click delete → Confirm → Check if ADMIN → Delete from DB → Refresh list

---

## 📋 FLOW DIAGRAM 5: UPDATE PROFILE

| Step | Action | Result |
|------|--------|--------|
| 🔵 **1** | User edits profile fields | Change name, email, phone |
| 🔵 **2** | Click "Save Changes" | Submit changes |
| 🟡 **3** | Validate email & phone format | If INVALID → 🔴 Show errors |
| 🟠 **4** | PUT /api/users/updateUser | Send update request |
| 🟡 **5** | Validate JWT token | If INVALID → 🔴 401 |
| 🟡 **6** | Check: own profile OR admin? | If NO → 🔴 403 "Cannot update" |
| 🟡 **7** | Check email unique? | If DUPLICATE → 🔴 "Email exists" |
| 🟣 **8** | Update user in database | Save changes |
| 🟢 **9** | Return updated user data | Success response |
| 🟢 **10** | Show success message | "Profile updated!" |

**Quick Summary:** Edit fields → Validate → Check permissions → Update DB → Show success

---

## 🔐 JWT TOKEN EXPLAINED

### **Token Structure**

```
HEADER.PAYLOAD.SIGNATURE

Header:     { "alg": "HS512" }
Payload:    {
              "sub": "john",
              "userId": 1,
              "role": "ADMIN",
              "exp": 1706709600
            }
Signature:  HMACSHA512(header + payload + secret)
```

### **Token Flow**

```
LOGIN → Generate Token → Store in localStorage → Send with every request → Validate on server
```

| When | What Happens |
|------|--------------|
| **At Login** | Server generates JWT with user info |
| **Stored** | Frontend saves in localStorage |
| **Every API Call** | Sent in header: `Authorization: Bearer <token>` |
| **On Server** | Validated: signature + expiration (24h) |
| **On Logout** | Frontend removes from localStorage |

---

## 🗄️ DATABASE SCHEMA

### **Users Table**

| Column | Type | Description |
|--------|------|-------------|
| `id` | BIGINT | Primary key (auto-increment) |
| `username` | VARCHAR(50) | Unique username |
| `email` | VARCHAR(100) | Unique email |
| `password` | VARCHAR(255) | BCrypt hashed password |
| `first_name` | VARCHAR(50) | First name |
| `last_name` | VARCHAR(50) | Last name |
| `phone_number` | VARCHAR(15) | Phone number |
| `role` | VARCHAR(20) | USER or ADMIN |
| `is_active` | BOOLEAN | Account active status |
| `created_at` | TIMESTAMP | Registration date |
| `updated_at` | TIMESTAMP | Last update date |

### **Sample Data**

```sql
-- Default Admin (Created automatically)
username: admin
email: admin@usermgmt.com
password: admin123 (hashed)
role: ADMIN

-- Regular User (Created via signup)
username: john_doe
email: john@example.com
password: user123 (hashed)
role: USER
```

---

## 📡 API ENDPOINTS

### **Authentication APIs**

| Endpoint | Method | Auth Required | Description |
|----------|--------|---------------|-------------|
| `/api/auth/signup` | POST | ❌ No | Register new user |
| `/api/auth/login` | POST | ❌ No | Login and get JWT |
| `/api/auth/validate` | GET | ✅ Yes | Validate token |

### **User Management APIs**

| Endpoint | Method | Auth Required | Role Required | Description |
|----------|--------|---------------|---------------|-------------|
| `/api/users/getAllUsers` | GET | ✅ Yes | Any | Get all users |
| `/api/users/getUser` | GET | ✅ Yes | Any | Get user by ID/username |
| `/api/users/updateUser` | PUT | ✅ Yes | Any (own) / ADMIN (any) | Update user |
| `/api/users/deleteUser` | DELETE | ✅ Yes | 🔴 ADMIN only | Delete user |

### **Other Endpoints**

| Endpoint | Description |
|----------|-------------|
| `/h2-console` | Database console (dev only) |
| `/swagger-ui.html` | API documentation |

---

## 🛡️ SECURITY FEATURES

### **7 Security Layers**

```
1. CORS Protection      → Only allows localhost:3000, localhost:5173
2. JWT Authentication   → All APIs (except signup/login) require JWT
3. Token Validation     → Check signature + expiration
4. Password Encryption  → BCrypt with 12 rounds
5. Role Authorization   → @PreAuthorize("hasRole('ADMIN')")
6. Input Validation     → Unique username/email, format checks
7. Spring Security      → SecurityContext with authorities
```

---

## 👥 WHO CAN DO WHAT?

| Action | Anonymous | USER | ADMIN |
|--------|-----------|------|-------|
| Sign Up | ✅ | ✅ | ✅ |
| Login | ✅ | ✅ | ✅ |
| View Users | ❌ | ✅ | ✅ |
| View Own Profile | ❌ | ✅ | ✅ |
| Update Own Profile | ❌ | ✅ | ✅ |
| Update Any Profile | ❌ | ❌ | ✅ |
| Delete User | ❌ | ❌ | ✅ |

---

## ⚠️ ERROR CODES

| Code | Meaning | Example |
|------|---------|---------|
| 🟢 **200** | Success | User fetched successfully |
| 🟢 **201** | Created | User registered |
| 🔴 **400** | Bad Request | Invalid email format |
| 🔴 **401** | Unauthorized | Invalid/expired token |
| 🔴 **403** | Forbidden | Non-admin tried to delete |
| 🔴 **404** | Not Found | User doesn't exist |
| 🔴 **500** | Server Error | Database connection failed |

---

## 🚀 QUICK START GUIDE

### **1. Start Backend**
```bash
cd /Users/mac/task1
mvn spring-boot:run
```
**Look for:** Admin user created message in logs

### **2. Start Frontend**
```bash
cd /Users/mac/user-management-frontend
npm start
```
**Opens at:** http://localhost:3000

### **3. Test Login**
- **Admin:** username: `admin`, password: `admin123`
- **Features:** Can delete users, see ADMIN badge

### **4. Create Regular User**
- Click "Sign up here"
- Create account (gets USER role automatically)
- Login and test features

---

## 📊 ARCHITECTURE SUMMARY

### **Data Flow**

```
User Action (React)
    → HTTP Request + JWT
    → Spring Security Filter
    → Controller
    → Service (Business Logic)
    → Repository
    → Database
    → Response back to React
```

### **Security Flow**

```
Login
    → Generate JWT
    → Store in localStorage
    → Every request sends JWT
    → Server validates JWT
    → Check role if needed
    → Allow/Deny access
```

---

**🎉 END OF GUIDE**

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`
- Role: `ADMIN`

**Total Pages: ~10**
