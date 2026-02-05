const { test, expect } = require('@playwright/test');
const { loginUser } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI, getUserViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Profile Update', () => {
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

    test('update firstName, lastName, email, phone successfully', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Update form fields
        await page.getByTestId('profile-first-name').fill('UpdatedFirst');
        await page.getByTestId('profile-last-name').fill('UpdatedLast');
        await page.getByTestId('profile-email').fill(`updated${Date.now()}@example.com`);
        await page.getByTestId('profile-phone').fill('9876543210');

        // Submit form
        await page.getByTestId('profile-save').click();

        // Verify success message
        await expect(page.getByTestId('profile-success')).toBeVisible();
        await expect(page.getByTestId('profile-success')).toContainText(/success/i);
    });

    test('success message shows after update', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Update first name
        await page.getByTestId('profile-first-name').fill('NewName');

        // Submit
        await page.getByTestId('profile-save').click();

        // Verify success message appears
        const successMessage = page.getByTestId('profile-success');
        await expect(successMessage).toBeVisible();
        await expect(successMessage).toContainText(/success/i);
    });

    test('updated data persists after page reload', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Update fields
        const newFirstName = 'PersistTest';
        const newEmail = `persist${Date.now()}@example.com`;

        await page.getByTestId('profile-first-name').fill(newFirstName);
        await page.getByTestId('profile-email').fill(newEmail);

        // Submit
        await page.getByTestId('profile-save').click();
        await expect(page.getByTestId('profile-success')).toBeVisible();

        // Reload page
        await page.reload();

        // Verify data persisted
        await expect(page.getByTestId('profile-first-name')).toHaveValue(newFirstName);
        await expect(page.getByTestId('profile-email')).toHaveValue(newEmail);
    });

    test('invalid email format shows error', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Enter invalid email
        await page.getByTestId('profile-email').fill('invalid-email');

        // Submit
        await page.getByTestId('profile-save').click();

        // Verify error message
        const errorMessage = page.getByTestId('profile-error');
        await expect(errorMessage).toBeVisible();
        await expect(errorMessage).toContainText(/valid email/i);
    });

    test('duplicate email shows error', async ({ page }) => {
        // Create another user
        const anotherUser = generateTestUser();
        const anotherResponse = await createUserViaAPI(anotherUser);
        const anotherToken = anotherResponse.token;

        try {
            // Login as first user
            await loginUser(page, testUser.username, testUser.password);
            await page.waitForURL('/dashboard.html');
            await page.goto('/profile.html');

            // Try to use another user's email
            await page.getByTestId('profile-email').fill(anotherUser.email);

            // Submit
            await page.getByTestId('profile-save').click();

            // Verify error message
            const errorMessage = page.getByTestId('profile-error');
            await expect(errorMessage).toBeVisible();
            await expect(errorMessage).toContainText(/already exists/i);

        } finally {
            // Cleanup another user
            await deleteUserViaAPI(anotherToken);
        }
    });

    test('cancel button resets form to original values', async ({ page }) => {
        await loginUser(page, testUser.username, testUser.password);
        await page.waitForURL('/dashboard.html');
        await page.goto('/profile.html');

        // Get original value
        const originalFirstName = await page.getByTestId('profile-first-name').inputValue();

        // Change value
        await page.getByTestId('profile-first-name').fill('ChangedName');

        // Click cancel
        await page.getByTestId('profile-cancel').click();

        // Verify form reset to original
        await expect(page.getByTestId('profile-first-name')).toHaveValue(originalFirstName);
    });
});
