# Frontend Quick Start Guide

This guide will help you get the User Management frontend up and running quickly.

## Prerequisites

1. **Backend Running**: The Spring Boot backend must be running on `http://localhost:8080`
2. **Node.js**: Version 16 or higher installed
3. **MySQL**: Database running with user_management database created

## Quick Start (3 Steps)

### Step 1: Start the Backend

```bash
mvn spring-boot:run
```

Wait until you see: "Started UserManagementApplication..."

### Step 2: Install Frontend Dependencies

```bash
npm install
```

This installs Playwright and testing dependencies.

### Step 3: Access the Application

Open your browser to:
```
http://localhost:8080
```

You should see the login page!

## Testing the Frontend

### Verify Implementation
```bash
./verify-frontend.sh
```

This checks that all 36 frontend files are present.

### Run E2E Tests

**Important**: Backend must be running before tests!

```bash
# Run all tests (headless)
npm test

# Run with visual UI (recommended for first time)
npm run test:ui

# Run and watch the browser
npm run test:headed

# Run specific browser
npm run test:chrome
npm run test:firefox
npm run test:webkit

# View test report
npm run test:report
```

## Manual Testing Flow

### 1. Create an Account
1. Go to http://localhost:8080
2. Click "Sign up" link
3. Fill in the form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `Test@1234` (watch the strength indicator!)
   - Confirm Password: `Test@1234`
   - First Name: `Test`
   - Last Name: `User`
   - Phone: `1234567890` (optional)
4. Click "Sign Up"
5. You should be redirected to the dashboard

### 2. View Dashboard
- Welcome message with your name
- Your user information displayed
- "Edit Profile" button
- "Logout" button

### 3. Edit Profile
1. Click "Edit Profile"
2. Update your information:
   - Email (must be valid format)
   - First Name
   - Last Name
   - Phone Number
   - Note: Username is disabled (cannot change)
3. Click "Save Changes"
4. See success message
5. Click "Cancel" to reset changes
6. Click "← Back to Dashboard" to return

### 4. Delete Account (Optional)
1. On Profile page, scroll to "Danger Zone"
2. Click "Delete Account"
3. Confirmation modal appears
4. Click "Delete My Account" to confirm (or "Cancel" to abort)
5. Account deleted, redirected to login
6. Verify you cannot login with deleted credentials

### 5. Logout
1. From Dashboard, click "Logout"
2. Redirected to login page
3. Token cleared from localStorage
4. Try accessing http://localhost:8080/dashboard.html - should redirect to login

## Features Checklist

### Authentication
- [ ] Signup creates new account and redirects to dashboard
- [ ] Login with valid credentials works
- [ ] Login with invalid credentials shows error
- [ ] Token is stored in localStorage after login
- [ ] Logout clears token and redirects to login
- [ ] Cannot access dashboard without login (redirects to login)
- [ ] Cannot access login page when already logged in (redirects to dashboard)

### Validation
- [ ] Email format validation works
- [ ] Password strength indicator updates in real-time
- [ ] Weak passwords are rejected
- [ ] Password mismatch shows error
- [ ] Username too short (< 3 chars) shows error
- [ ] Duplicate username/email shows error
- [ ] Phone number format validation works

### Profile Management
- [ ] Dashboard displays user data correctly
- [ ] Profile page shows current data
- [ ] Username field is disabled
- [ ] Update profile saves changes
- [ ] Success message shows after update
- [ ] Updated data persists after page reload
- [ ] Cancel button resets form
- [ ] Invalid email shows error
- [ ] Delete confirmation modal works
- [ ] Account deletion works and prevents login

### UI/UX
- [ ] Toast notifications appear for actions
- [ ] Loading states show during API calls
- [ ] Error messages are clear and helpful
- [ ] Forms are responsive on mobile
- [ ] Navigation links work correctly
- [ ] Modal dialogs can be opened and closed

## Browser Developer Tools Check

Open DevTools (F12) and check:

### Console Tab
- [ ] No JavaScript errors
- [ ] No 404 errors for resources

### Network Tab
- [ ] Login: POST to /api/auth/login returns 200
- [ ] Signup: POST to /api/auth/signup returns 200
- [ ] Get User: GET to /api/users/getUser has Authorization header
- [ ] Update User: PUT to /api/users/updateUser has Authorization header

### Application Tab → Local Storage
- [ ] After login: `authToken` key exists with JWT value
- [ ] After logout: `authToken` key is removed

## Troubleshooting

### Issue: "Cannot connect to server"
**Solution**: Make sure backend is running
```bash
# In another terminal
mvn spring-boot:run
```

### Issue: "Database connection error"
**Solution**: Ensure MySQL is running
```bash
# Check MySQL status
mysql -u root -p
# In MySQL prompt:
SHOW DATABASES;
# Should see 'user_management'
```

### Issue: Tests fail with timeout
**Solution**: Backend might not be ready
1. Stop tests
2. Verify backend is running at http://localhost:8080
3. Try accessing http://localhost:8080 in browser first
4. Run tests again

### Issue: "Email already exists" error
**Solution**: Either:
1. Use a different email address
2. Delete the existing user from database
3. Login with existing credentials instead

### Issue: Port 8080 already in use
**Solution**: Kill process using port 8080
```bash
# macOS/Linux
lsof -ti:8080 | xargs kill -9

# Windows
netstat -ano | findstr :8080
taskkill /PID <PID> /F
```

### Issue: Playwright browsers not installed
**Solution**: Install browsers
```bash
npx playwright install
```

## File Structure Reference

```
Frontend Files (src/main/resources/static/):
├── index.html         - Login page
├── signup.html        - Signup page
├── dashboard.html     - User dashboard
├── profile.html       - Profile edit page
├── css/
│   ├── styles.css     - Base styles
│   ├── auth.css       - Login/signup styles
│   ├── dashboard.css  - Dashboard styles
│   └── profile.css    - Profile styles
└── js/
    ├── config.js      - API configuration
    ├── auth-utils.js  - Auth utilities
    ├── api-client.js  - HTTP client
    ├── validators.js  - Form validators
    ├── ui-helpers.js  - UI utilities
    ├── login.js       - Login logic
    ├── signup.js      - Signup logic
    ├── dashboard.js   - Dashboard logic
    └── profile.js     - Profile logic

Test Files (tests/):
├── e2e/               - E2E test suites (11 files, 46 tests)
└── helpers/           - Test utilities (4 files)
```

## Test Statistics

- **Total Test Suites**: 11
- **Total Tests**: 46
- **Browsers**: Chromium, Firefox, WebKit
- **Test Categories**:
  - Authentication: 18 tests
  - User Profile: 12 tests
  - Navigation: 9 tests
  - Validation: 3 tests
  - Responsive: 4 tests

## API Endpoints Used

| Endpoint | Method | Auth Required | Purpose |
|----------|--------|---------------|---------|
| /api/auth/signup | POST | No | Create new user account |
| /api/auth/login | POST | No | Authenticate user |
| /api/users/getUser | GET | Yes | Get current user data |
| /api/users/updateUser | PUT | Yes | Update user profile |
| /api/users/deleteUser | DELETE | Yes | Delete user account |

## Security Notes

- JWT tokens are stored in localStorage
- Authorization header automatically added to authenticated requests
- Protected routes redirect to login if not authenticated
- Client-side validation provides first line of defense
- Passwords must meet strength requirements
- Username cannot be changed after creation

## Performance Tips

1. **Browser Caching**: Static files (CSS, JS) are cached by browser
2. **Minimal Dependencies**: No heavy frameworks, pure vanilla JS
3. **Efficient API Calls**: Data fetched only when needed
4. **Responsive Design**: Works on all device sizes

## Additional Documentation

- **TESTING_GUIDE.md** - Comprehensive testing documentation
- **FRONTEND_IMPLEMENTATION_SUMMARY.md** - Complete implementation details
- **README.md** - Main project documentation

## Support

If you encounter issues:

1. Check browser console for errors (F12)
2. Verify backend is running and accessible
3. Check MySQL database is running
4. Review TESTING_GUIDE.md for detailed troubleshooting
5. Run verification: `./verify-frontend.sh`

## Success Indicators

You'll know everything is working when:

✅ Login page loads without errors
✅ Can create a new account
✅ Dashboard shows user data after login
✅ Can update profile information
✅ All 46 E2E tests pass
✅ No errors in browser console
✅ Token is stored/cleared properly

## Next Steps

Once the basic frontend is working:

1. **Customize Styles**: Edit CSS files in `src/main/resources/static/css/`
2. **Add Features**: Extend functionality based on your needs
3. **Write More Tests**: Add tests for new features
4. **Deploy**: Build for production deployment

Enjoy your User Management application! 🎉
