const { test, expect } = require('@playwright/test');
const { loginUser, clearAuth, setToken } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Navigation and Redirects', () => {
    let testUser;
    let userToken;

    test.beforeEach(async () => {
        testUser = generateTestUser();
        const response = await createUserViaAPI(testUser);
        userToken = response.token;
    });

    test.afterEach(async () => {
        if (userToken) {
            try {
                await deleteUserViaAPI(userToken);
            } catch (error) {
                // Ignore cleanup errors
            }
        }
    });

    test('dashboard displays user data correctly', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Verify user data is displayed
        await expect(page.getByTestId('dashboard-username')).toContainText(testUser.username);
        await expect(page.getByTestId('dashboard-email')).toContainText(testUser.email);
        await expect(page.getByTestId('dashboard-full-name')).toContainText(`${testUser.firstName} ${testUser.lastName}`);
    });

    test('unauthenticated user redirected to login from dashboard', async ({ page }) => {
        // Ensure no token
        await page.goto('/index.html');
        await clearAuth(page);

        // Try to access dashboard
        await page.goto('/dashboard.html');

        // Should be redirected to login
        await expect(page).toHaveURL('/index.html');
    });

    test('unauthenticated user redirected to login from profile', async ({ page }) => {
        // Ensure no token
        await page.goto('/index.html');
        await clearAuth(page);

        // Try to access profile
        await page.goto('/profile.html');

        // Should be redirected to login
        await expect(page).toHaveURL('/index.html');
    });

    test('authenticated user redirected from login to dashboard', async ({ page }) => {
        // Set token directly
        await page.goto('/index.html');
        await setToken(page, userToken);

        // Try to access login page
        await page.goto('/index.html');

        // Should be redirected to dashboard
        await page.waitForURL('/dashboard.html');
        expect(page.url()).toContain('/dashboard.html');
    });

    test('authenticated user redirected from signup to dashboard', async ({ page }) => {
        // Set token directly
        await page.goto('/index.html');
        await setToken(page, userToken);

        // Try to access signup page
        await page.goto('/signup.html');

        // Should be redirected to dashboard
        await page.waitForURL('/dashboard.html');
        expect(page.url()).toContain('/dashboard.html');
    });
});
