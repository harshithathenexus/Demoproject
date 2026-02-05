// Signup page logic

// Redirect if already authenticated
redirectIfAuthenticated();

// Get form elements
const signupForm = document.getElementById('signup-form');
const passwordInput = document.getElementById('password');
const strengthFill = document.getElementById('strength-fill');
const strengthText = document.getElementById('strength-text');

// Password strength labels
const strengthLabels = {
    0: 'Too weak',
    1: 'Very weak',
    2: 'Weak',
    3: 'Good',
    4: 'Strong'
};

// Real-time password strength indicator
passwordInput.addEventListener('input', () => {
    const password = passwordInput.value;
    const strength = calculatePasswordStrength(password);

    // Update strength indicator
    strengthFill.className = 'password-strength-fill';
    strengthFill.classList.add(`strength-${strength}`);

    strengthText.className = 'strength-text';
    strengthText.classList.add(`strength-${strength}`);
    strengthText.textContent = strengthLabels[strength];
});

// Handle form submission
signupForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    // Clear previous errors
    hideError('signup-error');

    // Get form values
    const username = document.getElementById('username').value.trim();
    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirmPassword').value;
    const firstName = document.getElementById('firstName').value.trim();
    const lastName = document.getElementById('lastName').value.trim();
    const phoneNumber = document.getElementById('phoneNumber').value.trim();

    // Validate username
    if (!validateUsername(username)) {
        showError('signup-error', 'Username must be at least 3 characters long');
        return;
    }

    // Validate email
    if (!validateEmail(email)) {
        showError('signup-error', 'Please enter a valid email address');
        return;
    }

    // Validate password
    const passwordValidation = validatePassword(password);
    if (!passwordValidation.valid) {
        showError('signup-error', passwordValidation.errors[0]);
        return;
    }

    // Check password match
    if (password !== confirmPassword) {
        showError('signup-error', 'Passwords do not match');
        return;
    }

    // Validate phone number if provided
    if (phoneNumber && !validatePhoneNumber(phoneNumber)) {
        showError('signup-error', 'Please enter a valid phone number');
        return;
    }

    // Disable submit button
    const submitButton = signupForm.querySelector('button[type="submit"]');
    submitButton.disabled = true;
    submitButton.textContent = 'Creating account...';

    try {
        // Call signup API
        const response = await apiRequest('/api/auth/signup', 'POST', {
            username,
            email,
            password,
            firstName,
            lastName,
            phoneNumber: phoneNumber || undefined
        }, false); // Don't include auth header for signup

        // Store token
        setToken(response.token);

        // Show success message
        showToast('Account created successfully!', 'success');

        // Redirect to dashboard
        setTimeout(() => {
            window.location.href = '/dashboard.html';
        }, 500);

    } catch (error) {
        // Show error message
        let errorMessage = error.message || 'Signup failed. Please try again.';

        // Handle specific error cases
        if (errorMessage.includes('409') || errorMessage.toLowerCase().includes('already exists')) {
            errorMessage = 'Username or email already exists';
        }

        showError('signup-error', errorMessage);

        // Re-enable submit button
        submitButton.disabled = false;
        submitButton.textContent = 'Sign Up';
    }
});
