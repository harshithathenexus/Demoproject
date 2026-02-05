const { test, expect } = require('@playwright/test');
const { signupUser, getStoredToken } = require('../../helpers/auth-helper');
const { createUserViaAPI, deleteUserViaAPI, loginViaAPI } = require('../../helpers/api-helper');
const { generateTestUser } = require('../../helpers/test-data');

test.describe('Signup Flow', () => {
    let testUser;
    let createdToken;

    test.beforeEach(() => {
        testUser = generateTestUser();
    });

    test.afterEach(async () => {
        // Cleanup: delete test user if created
        if (createdToken) {
            try {
                await deleteUserViaAPI(createdToken);
            } catch (error) {
                // Ignore cleanup errors
            }
            createdToken = null;
        }
    });

    test('successful signup redirects to dashboard', async ({ page }) => {
        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill(testUser.password);
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-phone').fill(testUser.phoneNumber);
        await page.getByTestId('signup-submit').click();

        // Should redirect to dashboard
        await page.waitForURL('/dashboard.html');
        expect(page.url()).toContain('/dashboard.html');

        // Store token for cleanup
        createdToken = await getStoredToken(page);
    });

    test('token stored after signup', async ({ page }) => {
        await signupUser(page, testUser);
        await page.waitForURL('/dashboard.html');

        // Check token is stored
        const token = await getStoredToken(page);
        expect(token).not.toBeNull();
        expect(token.length).toBeGreaterThan(0);

        createdToken = token;
    });

    test('password strength indicator updates correctly', async ({ page }) => {
        await page.goto('/signup.html');

        const passwordInput = page.getByTestId('signup-password');
        const strengthIndicator = page.getByTestId('signup-password-strength');

        // Weak password
        await passwordInput.fill('weak');
        await expect(strengthIndicator).toContainText(/weak/i);

        // Medium password
        await passwordInput.fill('Test1234');
        const mediumText = await strengthIndicator.textContent();
        expect(mediumText.toLowerCase()).toMatch(/weak|good/i);

        // Strong password
        await passwordInput.fill('Test@1234');
        await expect(strengthIndicator).toContainText(/good|strong/i);
    });

    test('username too short shows error', async ({ page }) => {
        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill('ab'); // Less than 3 chars
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill(testUser.password);
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/username.*3.*character/i);
    });

    test('invalid email format shows error', async ({ page }) => {
        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill('invalid-email');
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill(testUser.password);
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/valid email/i);
    });

    test('weak password shows error', async ({ page }) => {
        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill('weak');
        await page.getByTestId('signup-confirm-password').fill('weak');
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        const errorText = await errorElement.textContent();
        expect(errorText.toLowerCase()).toMatch(/password.*8.*character|uppercase|lowercase|digit|special/i);
    });

    test('password mismatch shows error', async ({ page }) => {
        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(testUser.username);
        await page.getByTestId('signup-email').fill(testUser.email);
        await page.getByTestId('signup-password').fill(testUser.password);
        await page.getByTestId('signup-confirm-password').fill('DifferentPassword123!');
        await page.getByTestId('signup-first-name').fill(testUser.firstName);
        await page.getByTestId('signup-last-name').fill(testUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/password.*do not match/i);
    });

    test('duplicate username shows error', async ({ page }) => {
        // Create user first
        const response = await createUserViaAPI(testUser);
        createdToken = response.token;

        // Try to signup with same username
        const duplicateUser = generateTestUser();
        duplicateUser.username = testUser.username; // Same username

        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(duplicateUser.username);
        await page.getByTestId('signup-email').fill(duplicateUser.email);
        await page.getByTestId('signup-password').fill(duplicateUser.password);
        await page.getByTestId('signup-confirm-password').fill(duplicateUser.password);
        await page.getByTestId('signup-first-name').fill(duplicateUser.firstName);
        await page.getByTestId('signup-last-name').fill(duplicateUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/already exists/i);
    });

    test('duplicate email shows error', async ({ page }) => {
        // Create user first
        const response = await createUserViaAPI(testUser);
        createdToken = response.token;

        // Try to signup with same email
        const duplicateUser = generateTestUser();
        duplicateUser.email = testUser.email; // Same email

        await page.goto('/signup.html');
        await page.getByTestId('signup-username').fill(duplicateUser.username);
        await page.getByTestId('signup-email').fill(duplicateUser.email);
        await page.getByTestId('signup-password').fill(duplicateUser.password);
        await page.getByTestId('signup-confirm-password').fill(duplicateUser.password);
        await page.getByTestId('signup-first-name').fill(duplicateUser.firstName);
        await page.getByTestId('signup-last-name').fill(duplicateUser.lastName);
        await page.getByTestId('signup-submit').click();

        // Should show error
        const errorElement = page.getByTestId('signup-error');
        await expect(errorElement).toBeVisible();
        await expect(errorElement).toContainText(/already exists/i);
    });
});
