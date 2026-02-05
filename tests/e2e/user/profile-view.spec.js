const { test, expect } = require('@playwright/test');
const { loginUser } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Profile View', () => {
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

    test('profile page displays current user data', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Verify form is pre-filled
        await expect(page.getByTestId('profile-username')).toHaveValue(testUser.username);
        await expect(page.getByTestId('profile-email')).toHaveValue(testUser.email);
        await expect(page.getByTestId('profile-first-name')).toHaveValue(testUser.firstName);
        await expect(page.getByTestId('profile-last-name')).toHaveValue(testUser.lastName);
        await expect(page.getByTestId('profile-phone')).toHaveValue(testUser.phoneNumber);
    });

    test('username field is disabled', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Verify username field is disabled
        const usernameField = page.getByTestId('profile-username');
        await expect(usernameField).toBeDisabled();
    });
});
