// UI helper functions

/**
 * Show toast notification
 * @param {string} message - Message to display
 * @param {string} type - Type of toast (success, error, info)
 */
function showToast(message, type = 'info') {
    // Remove existing toast if any
    const existingToast = document.querySelector('.toast');
    if (existingToast) {
        existingToast.remove();
    }

    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.textContent = message;

    document.body.appendChild(toast);

    // Trigger animation
    setTimeout(() => toast.classList.add('show'), 10);

    // Auto remove after 4 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

/**
 * Show loading spinner in container
 * @param {string} containerId - ID of container to show spinner in
 */
function showLoading(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    const spinner = document.createElement('div');
    spinner.className = 'spinner';
    spinner.innerHTML = '<div class="spinner-border"></div>';

    container.appendChild(spinner);
}

/**
 * Hide loading spinner from container
 * @param {string} containerId - ID of container to hide spinner from
 */
function hideLoading(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    const spinner = container.querySelector('.spinner');
    if (spinner) {
        spinner.remove();
    }
}

/**
 * Show modal dialog
 * @param {string} modalId - ID of modal to show
 */
function showModal(modalId) {
    const modal = document.getElementById(modalId);
    if (!modal) return;

    modal.classList.add('show');
    document.body.style.overflow = 'hidden';
}

/**
 * Hide modal dialog
 * @param {string} modalId - ID of modal to hide
 */
function hideModal(modalId) {
    const modal = document.getElementById(modalId);
    if (!modal) return;

    modal.classList.remove('show');
    document.body.style.overflow = '';
}

/**
 * Display error message in element
 * @param {string} elementId - ID of element to show error in
 * @param {string} message - Error message
 */
function showError(elementId, message) {
    const element = document.getElementById(elementId);
    if (!element) return;

    element.textContent = message;
    element.classList.add('visible');
}

/**
 * Hide error message element
 * @param {string} elementId - ID of element to hide
 */
function hideError(elementId) {
    const element = document.getElementById(elementId);
    if (!element) return;

    element.textContent = '';
    element.classList.remove('visible');
}
