const { test, expect } = require('@playwright/test');
const { loginUser, setToken, clearAuth } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Navigation Flow', () => {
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

    test('login page to signup link works', async ({ page }) => {
        await page.goto('/index.html');
        await clearAuth(page);

        // Click signup link
        await page.getByTestId('signup-link').click();

        // Should navigate to signup page
        await expect(page).toHaveURL('/signup.html');
    });

    test('signup page to login link works', async ({ page }) => {
        await page.goto('/signup.html');
        await clearAuth(page);

        // Click login link
        await page.getByTestId('login-link').click();

        // Should navigate to login page
        await expect(page).toHaveURL('/index.html');
    });

    test('dashboard to profile link works', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Click profile link
        await page.getByTestId('profile-link').click();

        // Should navigate to profile page
        await expect(page).toHaveURL('/profile.html');
    });

    test('profile back to dashboard link works', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Click back to dashboard link
        await page.click('a[href="/dashboard.html"]');

        // Should navigate to dashboard
        await expect(page).toHaveURL('/dashboard.html');
    });
});
