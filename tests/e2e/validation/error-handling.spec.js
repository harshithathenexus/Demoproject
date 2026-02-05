const { test, expect } = require('@playwright/test');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Error Handling', () => {
    test('network error shows user-friendly message on login', async ({ page, context }) => {
        const testUser = generateTestUser();
        await page.goto('/index.html');

        // Go offline AFTER page loads
        await context.setOffline(true);

        await page.getByTestId('login-username').fill(testUser.username);
        await page.getByTestId('login-password').fill(testUser.password);
        await page.getByTestId('login-submit').click();

        // Should show network error
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/network|unable to connect|server/i);
    });

    test('network error shows user-friendly message on signup', async ({ page, context }) => {
        const testUser = generateTestUser();
        await page.goto('/signup.html');

        // Go offline AFTER page loads
        await context.setOffline(true);

        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill(testUser.password);
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show network error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/network|unable to connect|server/i);
    });

    test('invalid credentials show clear error message', async ({ page }) => {
        await page.goto('/index.html');
        await page.getByTestId('login-username').fill('nonexistentuser');
        await page.getByTestId('login-password').fill('WrongPassword123!');
        await page.getByTestId('login-submit').click();

        // Should show authentication error
        const errorElement = page.getByTestId('login-error');
        await expect(errorElement).toBeVisible();
        const errorText = await errorElement.textContent();
        expect(errorText.length).toBeGreaterThan(0);
    });
});
