const { test, expect } = require('@playwright/test');
const { loginUser, getStoredToken, clearAuth } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Login Flow', () => {
    let testUser;
    let userToken;

    test.beforeEach(async () => {
        // Create a test user for login tests
        testUser = generateTestUser();
        const response = await createUserViaAPI(testUser);
        userToken = response.token;
    });

    test.afterEach(async () => {
        // Cleanup: delete test user
        if (userToken) {
            try {
                await deleteUserViaAPI(userToken);
            } catch (error) {
                // Ignore cleanup errors
            }
        }
    });

    test('successful login with valid credentials redirects to dashboard', async ({ page }) => {
        await page.goto('/index.html');
        await page.getByTestId('login-username').fill(testUser.username);
        await page.getByTestId('login-password').fill(testUser.password);
        await page.getByTestId('login-submit').click();

        // Should redirect to dashboard
        await expect(page).toHaveURL('/dashboard.html');
    });

    test('token stored in localStorage after login', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Check token is stored
        const token = await getStoredToken(page);
        expect(token).not.toBeNull();
        expect(token.length).toBeGreaterThan(0);
    });

    test('invalid credentials show error message', async ({ page }) => {
        await page.goto('/index.html');
        await page.getByTestId('login-username').fill(testUser.username);
        await page.getByTestId('login-password').fill('WrongPassword123!');
        await page.getByTestId('login-submit').click();

        // Should show error message
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/invalid|incorrect|failed/i);
    });

    test('empty username shows validation error', async ({ page }) => {
        await page.goto('/index.html');
        await page.getByTestId('login-password').fill(testUser.password);
        await page.getByTestId('login-submit').click();

        // Wait for error to appear
        await page.waitForTimeout(100);

        // Should show error message
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/username.*required/i);
    });

    test('empty password shows validation error', async ({ page }) => {
        await page.goto('/index.html');
        await page.getByTestId('login-username').fill(testUser.username);
        await page.getByTestId('login-submit').click();

        // Should show error message
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/password.*required/i);
    });

    test('already authenticated user redirected to dashboard', async ({ page }) => {
        // First login
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Try to access login page
        await page.goto('/index.html');

        // Should be redirected to dashboard
        await expect(page).toHaveURL('/dashboard.html');
    });
});
