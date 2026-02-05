// Form validation utilities

/**
 * Validate email format
 * @param {string} email - Email address to validate
 * @returns {boolean} True if email is valid
 */
function validateEmail(email) {
    if (!email || email.trim() === '') {
        return false;
    }
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Validate password requirements
 * Requirements: 8+ chars, uppercase, lowercase, digit, special char
 * @param {string} password - Password to validate
 * @returns {object} { valid: boolean, errors: string[] }
 */
function validatePassword(password) {
    const errors = [];

    if (!password || password.length < 8) {
        errors.push('Password must be at least 8 characters long');
    }

    if (!/[A-Z]/.test(password)) {
        errors.push('Password must contain at least one uppercase letter');
    }

    if (!/[a-z]/.test(password)) {
        errors.push('Password must contain at least one lowercase letter');
    }

    if (!/[0-9]/.test(password)) {
        errors.push('Password must contain at least one digit');
    }

    if (!/[@$!%*?&#]/.test(password)) {
        errors.push('Password must contain at least one special character (@$!%*?&#)');
    }

    return {
        valid: errors.length === 0,
        errors
    };
}

/**
 * Calculate password strength (0-4)
 * @param {string} password - Password to evaluate
 * @returns {number} Strength score (0=very weak, 4=strong)
 */
function calculatePasswordStrength(password) {
    if (!password) return 0;

    let strength = 0;

    // Length check
    if (password.length >= 8) strength++;
    if (password.length >= 12) strength++;

    // Character type checks
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[@$!%*?&#]/.test(password)) strength++;

    return Math.min(strength, 4);
}

/**
 * Validate phone number format
 * Accepts: (123) 456-7890, 123-456-7890, 1234567890
 * @param {string} phone - Phone number to validate
 * @returns {boolean} True if phone is valid format
 */
function validatePhoneNumber(phone) {
    if (!phone || phone.trim() === '') {
        return true; // Phone is optional
    }
    const phoneRegex = /^[\d\s\-\(\)]+$/;
    const digitsOnly = phone.replace(/\D/g, '');
    return phoneRegex.test(phone) && digitsOnly.length >= 10;
}

/**
 * Validate username
 * Requirements: 3+ characters
 * @param {string} username - Username to validate
 * @returns {boolean} True if username is valid
 */
function validateUsername(username) {
    return username && username.trim().length >= 3;
}
