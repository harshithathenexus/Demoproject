



# Testing Guide

This document describes how to run the Playwright E2E tests for the User Management application.

## Prerequisites

1. **Backend Running**: Make sure the Spring Boot backend is running on `http://localhost:8080`
   ```bash
   mvn spring-boot:run
   ```

2. **MySQL Database**: Ensure MySQL is running with the correct database setup

3. **Node.js**: Node.js must be installed (v16 or higher)

4. **Dependencies Installed**:
   ```bash
   npm install
   ```

5. **Playwright Browsers**: Install Playwright browsers if not already installed
   ```bash
   npx playwright install
   ```

## Running Tests

### Run All Tests
```bash
npm test
```

### Run Tests with UI Mode (Recommended for Development)
```bash
npm run test:ui
```

### Run Tests in Headed Mode (See Browser)
```bash
npm run test:headed
```

### Run Tests on Specific Browser
```bash
npm run test:chrome
npm run test:firefox
npm run test:webkit
```

### Run Specific Test File
```bash
npx playwright test tests/e2e/auth/login.spec.js
```

### Run Tests in Debug Mode
```bash
npx playwright test --debug
```

### View Test Report
After running tests, view the HTML report:
```bash
npm run test:report
```

## Test Structure

```
tests/
├── e2e/
│   ├── auth/
│   │   ├── login.spec.js          # Login flow tests
│   │   ├── signup.spec.js         # Signup flow tests
│   │   └── logout.spec.js         # Logout flow tests
│   ├── user/
│   │   ├── profile-view.spec.js   # Profile viewing tests
│   │   ├── profile-update.spec.js # Profile update tests
│   │   └── account-delete.spec.js # Account deletion tests
│   ├── navigation/
│   │   ├── navigation.spec.js     # Navigation link tests
│   │   └── redirects.spec.js      # Auth redirect tests
│   ├── validation/
│   │   └── error-handling.spec.js # Error handling tests
│   └── ui/
│       └── responsive.spec.js     # Responsive design tests
└── helpers/
    ├── auth-helper.js             # Authentication utilities
    ├── api-helper.js              # API utilities
    ├── form-helper.js             # Form filling utilities
    └── test-data.js               # Test data generators
```

## Test Coverage

### Authentication Tests (tests/e2e/auth/)
- ✅ Login with valid credentials
- ✅ Login with invalid credentials
- ✅ Token storage after login
- ✅ Empty field validations
- ✅ Already authenticated redirect
- ✅ Successful signup
- ✅ Password strength validation
- ✅ Email format validation
- ✅ Duplicate username/email handling
- ✅ Logout functionality

### User Profile Tests (tests/e2e/user/)
- ✅ Profile data display
- ✅ Username field disabled
- ✅ Update user information
- ✅ Data persistence after reload
- ✅ Invalid email validation
- ✅ Duplicate email handling
- ✅ Cancel button functionality
- ✅ Account deletion with confirmation

### Navigation Tests (tests/e2e/navigation/)
- ✅ Login ↔ Signup navigation
- ✅ Dashboard → Profile navigation
- ✅ Profile → Dashboard navigation
- ✅ Authenticated user redirects
- ✅ Unauthenticated user redirects

### Validation Tests (tests/e2e/validation/)
- ✅ Network error handling
- ✅ Invalid credentials error messages
- ✅ Form validation errors

### Responsive Tests (tests/e2e/ui/)
- ✅ Mobile viewport (375px)
- ✅ Tablet viewport (768px)
- ✅ Desktop viewport (1920px)

## Test Data Management

Tests automatically:
- Create unique users for each test using timestamps
- Clean up test users after each test
- Handle concurrent test execution

## Debugging Tests

### Visual Debugging
```bash
npx playwright test --debug
```

### Trace Viewer (After Test Failure)
```bash
npx playwright show-trace trace.zip
```

### Take Screenshots
Tests automatically capture screenshots on failure.

## CI/CD Integration

For CI environments, tests run in headless mode with retries:
```bash
CI=true npm test
```

## Common Issues

### Backend Not Running
**Error**: `Error: connect ECONNREFUSED 127.0.0.1:8080`

**Solution**: Start the Spring Boot backend
```bash
mvn spring-boot:run
```

### Database Connection Issues
**Error**: Database connection errors in backend

**Solution**: Ensure MySQL is running and database is created
```bash
mysql -u root -p
CREATE DATABASE user_management;
```

### Port Already in Use
**Error**: `Port 8080 is already in use`

**Solution**: Stop other processes using port 8080
```bash
lsof -ti:8080 | xargs kill -9
```

### Test Timeouts
If tests timeout frequently, increase the timeout in `playwright.config.js`:
```javascript
timeout: 60000, // Increase from 30000
```

## Best Practices

1. **Run backend before tests**: Always ensure the Spring Boot app is running
2. **Clean state**: Tests handle cleanup automatically
3. **Parallel execution**: Tests are designed to run in parallel safely
4. **Unique data**: Each test creates unique user data with timestamps
5. **Cleanup**: Tests clean up after themselves (delete created users)

## Writing New Tests

Use the helper functions for consistency:

```javascript
const { test, expect } = require('@playwright/test');
const { loginUser, getStoredToken } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('My Test Suite', () => {
    let testUser;
    let userToken;

    test.beforeEach(async () => {
        testUser = generateTestUser();
        const response = await createUserViaAPI(testUser);
        userToken = response.token;
    });

    test.afterEach(async () => {
        if (userToken) {
            await deleteUserViaAPI(userToken);
        }
    });

    test('my test case', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        // ... test logic
    });
});
```

## Additional Resources

- [Playwright Documentation](https://playwright.dev)
- [Playwright Test API](https://playwright.dev/docs/api/class-test)
- [Best Practices](https://playwright.dev/docs/best-practices)
