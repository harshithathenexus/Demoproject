# Delete Account Security Model

## Overview
Proper access control for account deletion with role-based permissions.

## Security Rules

### ✅ Regular Users
- **CAN** delete their own account via `/api/users/deleteMyAccount`
- **CANNOT** delete other users' accounts
- **CANNOT** access `/api/users/deleteUser` (admin only)

### ✅ Admin Users
- **CAN** delete other users via `/api/users/deleteUser?id={userId}`
- **CANNOT** delete their own account via admin endpoint
- **CAN** delete their own account via `/api/users/deleteMyAccount` (same as regular users)

## API Endpoints

### 1. `/api/users/deleteMyAccount` (DELETE)
**Access:** Any authenticated user
**Purpose:** Delete your own account
**Security:** No admin required, automatically deletes the authenticated user

**Example:**
```bash
curl -X DELETE http://localhost:8080/api/users/deleteMyAccount \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response:**
```json
{
  "message": "Account deleted successfully"
}
```

---

### 2. `/api/users/deleteUser?id={userId}` (DELETE)
**Access:** Admin only
**Purpose:** Admin deletes another user
**Security:**
- Requires `ADMIN` role
- Cannot delete yourself (even as admin)
- Requires `id` parameter

**Example:**
```bash
curl -X DELETE "http://localhost:8080/api/users/deleteUser?id=123" \
  -H "Authorization: Bearer ADMIN_TOKEN"
```

**Response (Success):**
```json
{
  "message": "User account deleted successfully"
}
```

**Response (Admin tries to delete self):**
```json
{
  "error": "Admins cannot delete their own account"
}
```

**Response (Non-admin tries to use):**
```json
{
  "error": "Access Denied",
  "status": 403
}
```

## Implementation Details

### Backend Security (`UserController.java`)

```java
// Regular users delete their own account
@DeleteMapping("/deleteMyAccount")
public ResponseEntity<Map<String, String>> deleteMyAccount() {
    // No @PreAuthorize - any authenticated user can use this
    // Automatically gets current user from SecurityContext
    // Deletes only THEIR account
}

// Admin deletes other users
@PreAuthorize("hasRole('ADMIN')")
@DeleteMapping("/deleteUser")
public ResponseEntity<Map<String, String>> deleteUser(@RequestParam Long id) {
    // Requires ADMIN role
    // Checks: prevents admin from deleting themselves
    // Requires id parameter (no longer optional)
}
```

### Frontend (`profile.js`)

```javascript
// User clicks "Delete Account" button
await apiRequest('/api/users/deleteMyAccount', 'DELETE', null, true);
// Uses /deleteMyAccount endpoint (not /deleteUser)
// Only deletes their own account
```

## Security Checks

1. **Method Security:** `@EnableMethodSecurity` is enabled
2. **Role Check:** `@PreAuthorize("hasRole('ADMIN')")` on admin endpoint
3. **Self-Deletion Prevention:** Admin cannot delete themselves via admin endpoint
4. **Auto-User Detection:** `/deleteMyAccount` automatically gets current user from token

## Testing

Run the security test script:

```bash
./test-delete-security.sh
```

**Expected Results:**
- ✅ User can delete their own account
- ✅ User CANNOT delete another user's account (403 Forbidden)
- ✅ Admin can delete other users
- ✅ Admin CANNOT delete themselves via admin endpoint

## Frontend Testing (Manual)

### As Regular User:
1. Login as regular user
2. Go to Profile
3. Click "Delete Account" → Confirm
4. ✅ Should work - redirects to login

### As Admin (requires admin user):
1. Login as admin
2. Cannot delete own account via frontend (uses user endpoint)
3. Can delete other users via admin interface (if implemented)

## Playwright Tests

The tests use `/deleteMyAccount` endpoint, which works for regular users:

```bash
npm test tests/e2e/user/account-delete.spec.js
```

All tests should pass now! ✅

## Summary

| Action | User | Admin |
|--------|------|-------|
| Delete own account | ✅ Yes (`/deleteMyAccount`) | ✅ Yes (`/deleteMyAccount`) |
| Delete other accounts | ❌ No (403 Forbidden) | ✅ Yes (`/deleteUser?id=X`) |
| Delete self via admin endpoint | N/A | ❌ No (prevented) |

**Security Status:** ✅ Properly Enforced
