const { test, expect } = require('@playwright/test');
const { loginUser, getStoredToken, clearAuth } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Logout Flow', () => {
    let testUser;
    let userToken;

    test.beforeEach(async () => {
        // Create a test user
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

    test('logout clears token from localStorage', async ({ page }) => {
        // Login first
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Verify token exists
        let token = await getStoredToken(page);
        expect(token).not.toBeNull();

        // Click logout
        await page.getByTestId('logout-button').click();

        // Wait for redirect
        await page.waitForURL('/index.html');

        // Verify token is cleared
        token = await getStoredToken(page);
        expect(token).toBeNull();
    });

    test('logout redirects to login page', async ({ page }) => {
        // Login first
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Click logout
        await page.getByTestId('logout-button').click();

        // Should redirect to login
        await page.waitForURL('/index.html');
        expect(page.url()).toContain('/index.html');
    });

    test('cannot access dashboard after logout', async ({ page }) => {
        // Login first
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Logout
        await page.getByTestId('logout-button').click();
        await page.waitForURL('/index.html');

        // Try to access dashboard
        await page.goto('/dashboard.html');

        // Should be redirected back to login
        await expect(page).toHaveURL('/index.html');
    });
});
