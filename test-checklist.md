# Testing Checklist

Use this checklist to verify all functionality works correctly.

## Pre-Testing Setup

- [ ] MySQL server is running
- [ ] Database `user_management_db` is created
- [ ] Application.properties has correct MySQL credentials
- [ ] Application starts without errors on port 8080

## Backend API Testing

### Authentication Endpoints

#### Signup (POST /api/auth/signup)
- [ ] Successful signup with valid data returns 201
- [ ] Returns JWT token and user data
- [ ] Duplicate username returns 409 Conflict
- [ ] Duplicate email returns 409 Conflict
- [ ] Invalid email format returns 400
- [ ] Weak password returns 400
- [ ] Missing required fields returns 400

#### Login (POST /api/auth/login)
- [ ] Successful login returns 200
- [ ] Returns JWT token and user data
- [ ] Invalid username returns 401
- [ ] Invalid password returns 401
- [ ] Missing fields returns 400
- [ ] Can login with username
- [ ] Can login with email

### User Management Endpoints

#### Get Profile (GET /api/users/me)
- [ ] Returns user data with valid token
- [ ] Returns 401 without token
- [ ] Returns 401 with invalid token
- [ ] Returns 401 with expired token

#### Update Profile (PUT /api/users/me)
- [ ] Successfully updates firstName
- [ ] Successfully updates lastName
- [ ] Successfully updates email
- [ ] Successfully updates phoneNumber
- [ ] Returns 401 without token
- [ ] Returns 400 with invalid email
- [ ] Returns 409 with duplicate email

#### Delete Account (DELETE /api/users/me)
- [ ] Successfully deletes account with valid token
- [ ] Returns 401 without token
- [ ] User cannot login after deletion

## Frontend Testing

### Login Page (/)

#### UI Elements
- [ ] Page loads correctly
- [ ] Form displays with username and password fields
- [ ] "Sign up" link is visible and works
- [ ] Submit button is visible

#### Functionality
- [ ] Validation shows error for empty username
- [ ] Validation shows error for empty password
- [ ] Loading spinner shows during submission
- [ ] Successful login redirects to dashboard
- [ ] Invalid credentials show error message
- [ ] Token is saved to localStorage
- [ ] Already authenticated users redirect to dashboard

### Signup Page (/signup.html)

#### UI Elements
- [ ] All form fields display correctly
- [ ] Password strength indicator shows
- [ ] "Sign in" link works
- [ ] Submit button is visible

#### Functionality
- [ ] Validation for username (min 3 chars)
- [ ] Email validation works
- [ ] Password strength indicator updates
- [ ] Password requirements are enforced
- [ ] Confirm password validation works
- [ ] Phone number validation works
- [ ] Loading spinner shows during submission
- [ ] Successful signup redirects to dashboard
- [ ] Duplicate username shows error
- [ ] Duplicate email shows error
- [ ] Token is saved to localStorage

### Dashboard Page (/dashboard.html)

#### UI Elements
- [ ] Navigation bar shows username
- [ ] Welcome message displays
- [ ] Profile link works
- [ ] Logout button works
- [ ] Account information displays

#### Functionality
- [ ] Redirects to login if not authenticated
- [ ] Loads current user data
- [ ] Displays user information correctly
- [ ] Profile link navigates to /profile.html
- [ ] Logout clears token and redirects

### Profile Page (/profile.html)

#### UI Elements
- [ ] Navigation bar shows
- [ ] Form displays with current user data
- [ ] All fields are pre-populated
- [ ] Username field is disabled
- [ ] Save and Cancel buttons show
- [ ] Delete account button shows
- [ ] Account info section displays

#### Functionality
- [ ] Redirects to login if not authenticated
- [ ] Loads current user data on page load
- [ ] Save button updates profile
- [ ] Email validation works
- [ ] Phone validation works
- [ ] Success message shows after update
- [ ] Cancel button reloads page
- [ ] Delete confirmation modal shows
- [ ] Delete account removes user and redirects

## UI/UX Testing

### Responsive Design
- [ ] Works on desktop (1920x1080)
- [ ] Works on laptop (1366x768)
- [ ] Works on tablet (768x1024)
- [ ] Works on mobile (375x667)
- [ ] Navigation adapts to screen size
- [ ] Forms are usable on mobile

### Accessibility
- [ ] All inputs have labels
- [ ] Tab navigation works
- [ ] Error messages are readable
- [ ] Color contrast is sufficient
- [ ] Loading states are visible

### User Experience
- [ ] Toast notifications appear and disappear
- [ ] Loading spinners show during API calls
- [ ] Error messages are clear
- [ ] Success messages are encouraging
- [ ] Navigation is intuitive
- [ ] Forms are easy to fill

## Security Testing

### Password Security
- [ ] Passwords are hashed in database (not plain text)
- [ ] BCrypt is used for hashing
- [ ] Password requirements are enforced

### JWT Security
- [ ] Tokens expire after 1 hour
- [ ] Invalid tokens are rejected
- [ ] Expired tokens are rejected
- [ ] Token contains correct claims

### Input Validation
- [ ] SQL injection attempts are blocked
- [ ] XSS attempts are sanitized
- [ ] Special characters in username work
- [ ] Long inputs are handled

### CORS
- [ ] Same-origin requests work
- [ ] Cross-origin requests are blocked (if configured)

## Database Testing

### User Table
- [ ] Users are created correctly
- [ ] Username is unique
- [ ] Email is unique
- [ ] Timestamps are set automatically
- [ ] isActive defaults to true
- [ ] Updates modify updatedAt timestamp

## Performance Testing

- [ ] Login responds within 1 second
- [ ] Signup responds within 2 seconds
- [ ] Profile load responds within 1 second
- [ ] Profile update responds within 1 second
- [ ] No memory leaks in browser
- [ ] No console errors

## Error Handling

### Backend Errors
- [ ] 400 errors return validation details
- [ ] 401 errors return appropriate message
- [ ] 404 errors return not found message
- [ ] 409 errors return conflict details
- [ ] 500 errors return generic message

### Frontend Errors
- [ ] Network errors show user-friendly message
- [ ] API errors display correctly
- [ ] Validation errors are highlighted
- [ ] Modal errors don't crash page

## Unit Tests

Run: `mvn test`

- [ ] UserRepositoryTest passes
- [ ] UserServiceTest passes
- [ ] AuthControllerTest passes
- [ ] UserControllerTest passes
- [ ] AuthenticationIntegrationTest passes

## Integration Testing

- [ ] Full signup → login → profile flow works
- [ ] User can update profile multiple times
- [ ] User can delete account
- [ ] Logout and login again works
- [ ] Multiple users can be created

## Browser Compatibility

- [ ] Works in Chrome
- [ ] Works in Firefox
- [ ] Works in Safari
- [ ] Works in Edge

## Clean Up Testing

- [ ] Test user data can be deleted
- [ ] Database can be reset
- [ ] Application can be restarted
- [ ] Logs are readable

---

## Testing Results Summary

**Date Tested**: _______________

**Tested By**: _______________

**Pass Rate**: _____/_____ (____%)

**Critical Issues**: 

**Minor Issues**:

**Notes**:

---

## Automated Testing Commands

```bash
# Run all unit tests
mvn test

# Run specific test
mvn test -Dtest=UserRepositoryTest

# Run with coverage
mvn clean test jacoco:report

# Test API with curl
./test-api.sh  # (create this script if needed)

# Start application
mvn spring-boot:run

# Check application health
curl http://localhost:8080/api/auth/signup

# Load test (optional)
# ab -n 1000 -c 10 http://localhost:8080/
```
