// Test data generators

/**
 * Generate a unique test user with timestamp and random number
 * @returns {object} User data object
 */
function generateTestUser() {
    const timestamp = Date.now();
    const random = Math.floor(Math.random() * 10000);
    const unique = `${timestamp}${random}`;
    return {
        username: `testuser${unique}`,
        email: `test${unique}@example.com`,
        password: 'Test@1234',
        firstName: 'Test',
        lastName: 'User',
        phoneNumber: '1234567890'
    };
}

/**
 * Generate a valid password
 * @returns {string} Valid password
 */
function generateValidPassword() {
    return 'Test@1234';
}

/**
 * Generate a weak password
 * @returns {string} Weak password (doesn't meet requirements)
 */
function generateWeakPassword() {
    return 'weak';
}

module.exports = {
    generateTestUser,
    generateValidPassword,
    generateWeakPassword
};
