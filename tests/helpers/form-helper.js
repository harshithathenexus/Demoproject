// Form filling helper functions

/**
 * Fill login form
 * @param {import('@playwright/test').Page} page
 * @param {string} username
 * @param {string} password
 */
async function fillLoginForm(page, username, password) {
    await page.getByTestId('login-username').fill(username);
    await page.getByTestId('login-password').fill(password);
}

/**
 * Fill signup form
 * @param {import('@playwright/test').Page} page
 * @param {object} userData
 */
async function fillSignupForm(page, userData) {
    await page.getByTestId('signup-username').fill(userData.username);
    await page.getByTestId('signup-email').fill(userData.email);
    await page.getByTestId('signup-password').fill(userData.password);
    await page.getByTestId('signup-confirm-password').fill(userData.password || userData.confirmPassword);
    await page.getByTestId('signup-first-name').fill(userData.firstName);
    await page.getByTestId('signup-last-name').fill(userData.lastName);
    if (userData.phoneNumber) {
        await page.getByTestId('signup-phone').fill(userData.phoneNumber);
    }
}

/**
 * Fill profile form
 * @param {import('@playwright/test').Page} page
 * @param {object} userData
 */
async function fillProfileForm(page, userData) {
    if (userData.email) {
        await page.getByTestId('profile-email').fill(userData.email);
    }
    if (userData.firstName) {
        await page.getByTestId('profile-first-name').fill(userData.firstName);
    }
    if (userData.lastName) {
        await page.getByTestId('profile-last-name').fill(userData.lastName);
    }
    if (userData.phoneNumber) {
        await page.getByTestId('profile-phone').fill(userData.phoneNumber);
    }
}

module.exports = {
    fillLoginForm,
    fillSignupForm,
    fillProfileForm
};
