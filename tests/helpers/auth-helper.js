// Authentication helper functions for tests

/**
 * Login user via UI
 * @param {import('@playwright/test').Page} page
 * @param {string} username
 * @param {string} password
 */
async function loginUser(page, username, password) {
    await page.goto('/index.html');
    await page.getByTestId('login-username').fill(username);
    await page.getByTestId('login-password').fill(password);
    await page.getByTestId('login-submit').click();
}

/**
 * Signup user via UI
 * @param {import('@playwright/test').Page} page
 * @param {object} userData
 */
async function signupUser(page, userData) {
    await page.goto('/signup.html');
    await page.getByTestId('signup-username').fill(userData.username);
    await page.getByTestId('signup-email').fill(userData.email);
    await page.getByTestId('signup-password').fill(userData.password);
    await page.getByTestId('signup-confirm-password').fill(userData.password);
    await page.getByTestId('signup-first-name').fill(userData.firstName);
    await page.getByTestId('signup-last-name').fill(userData.lastName);
    if (userData.phoneNumber) {
        await page.getByTestId('signup-phone').fill(userData.phoneNumber);
    }
    await page.getByTestId('signup-submit').click();
}

/**
 * Get stored token from localStorage
 * @param {import('@playwright/test').Page} page
 * @returns {Promise<string|null>}
 */
async function getStoredToken(page) {
    return await page.evaluate(() => localStorage.getItem('authToken'));
}

/**
 * Clear authentication (remove token)
 * @param {import('@playwright/test').Page} page
 */
async function clearAuth(page) {
    await page.evaluate(() => localStorage.removeItem('authToken'));
}

/**
 * Set token in localStorage
 * @param {import('@playwright/test').Page} page
 * @param {string} token
 */
async function setToken(page, token) {
    await page.evaluate((t) => localStorage.setItem('authToken', t), token);
}

module.exports = {
    loginUser,
    signupUser,
    getStoredToken,
    clearAuth,
    setToken
};
