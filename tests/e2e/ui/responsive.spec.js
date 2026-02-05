const { test, expect } = require('@playwright/test');
const { loginUser } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Responsive Design', () => {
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

    test('mobile viewport - login page renders correctly', async ({ page }) => {
        await page.setViewportSize({ width: 375, height: 667 });
        await page.goto('/index.html');

        // Verify key elements are visible
        await expect(page.getByTestId('login-username')).toBeVisible();
        await expect(page.getByTestId('login-password')).toBeVisible();
        await expect(page.getByTestId('login-submit')).toBeVisible();
        await expect(page.getByTestId('signup-link')).toBeVisible();
    });

    test('tablet viewport - dashboard renders correctly', async ({ page }) => {
        await page.setViewportSize({ width: 768, height: 1024 });
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');

        // Verify key elements are visible
        await expect(page.getByTestId('dashboard-welcome')).toBeVisible();
        await expect(page.getByTestId('dashboard-username')).toBeVisible();
        await expect(page.getByTestId('profile-link')).toBeVisible();
        await expect(page.getByTestId('logout-button')).toBeVisible();
    });

    test('desktop viewport - profile page renders correctly', async ({ page }) => {
        await page.setViewportSize({ width: 1920, height: 1080 });
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Verify form elements are visible
        await expect(page.getByTestId('profile-username')).toBeVisible();
        await expect(page.getByTestId('profile-email')).toBeVisible();
        await expect(page.getByTestId('profile-save')).toBeVisible();
        await expect(page.getByTestId('profile-delete')).toBeVisible();
    });

    test('mobile viewport - signup form is usable', async ({ page }) => {
        await page.setViewportSize({ width: 375, height: 667 });
        await page.goto('/signup.html');

        // Fill and submit form
        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill(testUser.password);
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);

        // Verify submit button is clickable
        const submitButton = page.getByTestId('signup-submit');
        await expect(submitButton).toBeVisible();
        await expect(submitButton).toBeEnabled();
    });
});
