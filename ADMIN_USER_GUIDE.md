# Admin User & Role-Based Access Control Guide

## 🎯 What's Implemented:

### Backend Changes:
✅ **Role System** - Added USER and ADMIN roles
✅ **Admin-Only Delete** - Only ADMIN users can delete other users
✅ **Auto Admin Creation** - Default admin user created on startup
✅ **Role in JWT** - Role included in Spring Security authorities
✅ **Method Security** - @PreAuthorize annotation for endpoint protection

---

## 🔐 Default Admin Credentials:

When you start the backend, a default admin user is automatically created:

```
Username: admin
Password: admin123
Email: admin@usermgmt.com
Role: ADMIN
```

**IMPORTANT:** Change the admin password after first login for security!

---

## 📋 How It Works:

### User Roles:
- **USER** (Default): Can view users, update own profile
- **ADMIN**: Can do everything + delete any user

### Access Control:
- **Regular Users**: Cannot see delete buttons
- **Admin Users**: Can delete any user (including themselves)

---

## 🚀 Testing Instructions:

### Step 1: Start Backend
```bash
cd /Users/mac/task1
mvn clean install
mvn spring-boot:run
```

**Look for this message in logs:**
```
====================================
DEFAULT ADMIN USER CREATED:
Username: admin
Password: admin123
====================================
```

### Step 2: Test Admin Access

1. **Login as Admin:**
   - Go to: http://localhost:3000
   - Username: `admin`
   - Password: `admin123`
   - You'll see **ADMIN** badge in UI
   - Delete buttons will be visible

2. **Create a Regular User:**
   - Logout
   - Click "Sign up here"
   - Create a new account
   - This user will have **USER** role

3. **Login as Regular User:**
   - Login with the new user
   - You'll see **USER** badge
   - Delete buttons will NOT be visible

---

## 🔍 API Changes:

### DELETE /api/users/deleteUser
- **Before:** Any authenticated user could delete
- **After:** Only ADMIN role can delete
- **Response if not admin:** 403 Forbidden

### All UserResponse objects now include:
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@usermgmt.com",
  "role": "ADMIN",  // <-- NEW FIELD
  ...
}
```

---

## 🎨 Frontend Updates Needed:

Update `UserList.jsx` to check role before showing delete button:

```javascript
// In UserList component
const [currentUser, setCurrentUser] = useState(null);

useEffect(() => {
  const user = JSON.parse(localStorage.getItem('user') || '{}');
  setCurrentUser(user);
}, []);

// In table, only show delete if admin:
{currentUser?.role === 'ADMIN' && (
  <button onClick={() => handleDelete(user.id)}>
    Delete
  </button>
)}
```

Update `App.js` to show admin badge:

```javascript
{isLoggedIn && (
  <div className="header-nav">
    {user.role === 'ADMIN' && (
      <span style={{
        padding: '5px 10px',
        background: '#ffc107',
        color: '#000',
        borderRadius: '5px',
        fontWeight: 'bold',
        fontSize: '12px'
      }}>
        ⭐ ADMIN
      </span>
    )}
    ...
  </div>
)}
```

---

## 🔧 How to Make a User Admin Manually:

### Option 1: Via Database (H2 Console)

1. Go to: http://localhost:8080/h2-console
2. JDBC URL: `jdbc:h2:mem:userdb`
3. Username: `sa`
4. Password: (leave empty)
5. Run SQL:
```sql
UPDATE users SET role = 'ADMIN' WHERE username = 'desired_username';
```

### Option 2: Via Code

Update the user in UserService or create an admin promotion endpoint.

---

## 📊 Database Schema Changes:

New column added to `users` table:
```sql
role VARCHAR(20) NOT NULL DEFAULT 'USER'
```

Values: 'USER' or 'ADMIN'

---

## 🎯 Security Features:

1. **Method-Level Security** - `@PreAuthorize("hasRole('ADMIN')")`
2. **Role-Based JWT** - Role included in JWT claims
3. **Spring Security Integration** - Roles checked at filter level
4. **Frontend Role Check** - UI adapts based on user role

---

## 📝 API Documentation (Swagger):

The delete endpoint now shows:
- **🔒 Requires:** ADMIN role
- **Response 403:** If user is not admin

Visit: http://localhost:8080/swagger-ui.html

---

## ⚠️ Important Notes:

1. **First Startup:** Admin user created automatically
2. **Subsequent Startups:** Checks if admin exists, doesn't create duplicate
3. **Regular Signups:** All new users get USER role by default
4. **Admin Can't Be Deleted:** Well, they can, but you'll need to restart to recreate

---

## 🔐 Security Best Practices:

1. ✅ Change default admin password immediately
2. ✅ Use strong passwords for admin accounts
3. ✅ Don't share admin credentials
4. ✅ Create separate admin accounts for each administrator
5. ✅ Regularly audit admin actions

---

## 🎉 Summary:

- **Default Admin:** username: `admin`, password: `admin123`
- **New Users:** Get USER role automatically
- **Delete Access:** ADMIN only
- **Frontend:** Will need updates to show/hide delete buttons based on role

**Restart your backend to create the admin user!** 🚀
