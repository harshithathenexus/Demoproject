const { test, expect } = require('@playwright/test');
const { loginUser, clearAuth } = require('../../helpers/auth-helper');
const { createUserViaAPI, loginViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Account Delete', () => {
    let testUser;
    let userToken;

    test.beforeEach(async () => {
        testUser = generateTestUser();
        const response = await createUserViaAPI(testUser);
        userToken = response.token;
    });

    test.afterEach(async () => {
        // Try to cleanup, but ignore errors (user may already be deleted)
        if (userToken) {
            try {
                await deleteUserViaAPI(userToken);
            } catch (error) {
                // Ignore - user may have been deleted in the test
            }
        }
    });

    test('delete button shows confirmation modal', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Click delete button
        await page.getByTestId('profile-delete').click();

        // Verify modal is shown
        const modal = page.getByTestId('delete-modal');
        await expect(modal).toBeVisible();
    });

    test('cancel delete closes modal without deletion', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Open modal
        await page.getByTestId('profile-delete').click();
        await expect(page.getByTestId('delete-modal')).toBeVisible();

        // Click cancel
        await page.getByTestId('delete-cancel').click();

        // Modal should be hidden
        await expect(page.getByTestId('delete-modal')).not.toBeVisible();

        // User should still be able to use the app
        await page.goto('/dashboard.html');
        await expect(page).toHaveURL('/dashboard.html');
    });

    test('confirm delete removes account and redirects', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Open modal and confirm delete
        await page.getByTestId('profile-delete').click();
        await expect(page.getByTestId('delete-modal')).toBeVisible();
        await page.getByTestId('delete-confirm').click();

        // Should redirect to login (increased timeout)
        await page.waitForURL('/index.html', { timeout: 15000 });
        expect(page.url()).toContain('/index.html');
    });

    test('deleted user cannot login', async ({ page }) => {
        // Login and delete account
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        await page.getByTestId('profile-delete').click();
        await expect(page.getByTestId('delete-modal')).toBeVisible();
        await page.getByTestId('delete-confirm').click();
        await page.waitForURL('/index.html', { timeout: 15000 });

        // Try to login with deleted credentials
        await page.goto('/index.html');
        await clearAuth(page);

        await page.getByTestId('login-username').fill(testUser.username);
        await page.getByTestId('login-password').fill(testUser.password);
        await page.getByTestId('login-submit').click();

        // Should show error
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
    });
});
