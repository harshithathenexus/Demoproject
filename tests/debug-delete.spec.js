const { test, expect } = require('@playwright/test');
const { loginUser } = require('./helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI } = require('./helpers/api-helper');
const { generateTestUser } = require('./helpers/test-data');

test('debug account delete', async ({ page }) => {
    // Create test user
    const testUser = generateTestUser();
    const response = await createUserViaAPI(testUser);
    const userToken = response.token;

    // Listen to console messages
    page.on('console', msg => console.log('BROWSER LOG:', msg.text()));

    // Listen to network requests
    page.on('response', response => {
        if (response.url().includes('deleteUser')) {
            console.log('DELETE API Response:', response.status(), response.statusText());
        }
    });

    // Login and navigate to profile
    await loginUser(page, testUser.username, testUser.password);
    await page.waitForURL('/dashboard.html');
    await page.goto('/profile.html');

    // Open delete modal
    await page.getByTestId('profile-delete').click();
    await page.waitForTimeout(500);

    // Check if modal is visible
    const modalVisible = await page.getByTestId('delete-modal').isVisible();
    console.log('Modal visible:', modalVisible);

    // Click confirm delete
    console.log('Clicking delete confirm button...');
    await page.getByTestId('delete-confirm').click();

    // Wait a bit to see what happens
    await page.waitForTimeout(5000);

    // Check current URL
    console.log('Current URL after delete:', page.url());

    // Check if there are any error messages
    const errorVisible = await page.getByTestId('profile-error').isVisible();
    if (errorVisible) {
        const errorText = await page.getByTestId('profile-error').textContent();
        console.log('Error message shown:', errorText);
    }

    // Cleanup
    try {
        await deleteUserViaAPI(userToken);
    } catch (e) {
        // Ignore
    }
});
