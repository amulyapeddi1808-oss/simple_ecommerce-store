/**
 * Custom JavaScript for E-Commerce Store
 * Handles interactions, validations, and dynamic behaviors
 */

// ===========================
// DOM Ready
// ===========================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all functions when DOM is ready
    initializeQuantityValidation();
    initializeFormValidation();
    initializeCartUpdates();
    initializeConfirmations();
    initializeSmoothScroll();
    initializeTooltips();
});

// ===========================
// Quantity Validation
// ===========================

/**
 * Validates product quantity input
 */
function initializeQuantityValidation() {
    const quantityInputs = document.querySelectorAll('input[name="quantity"]');
    
    quantityInputs.forEach(input => {
        input.addEventListener('change', function() {
            const maxStock = parseInt(this.getAttribute('max')) || 999;
            const currentValue = parseInt(this.value) || 1;
            
            if (currentValue > maxStock) {
                this.value = maxStock;
                showAlert(`Maximum available quantity is ${maxStock}`, 'warning');
            } else if (currentValue < 1) {
                this.value = 1;
                showAlert('Quantity must be at least 1', 'warning');
            }
        });
        
        input.addEventListener('keypress', function(e) {
            if (!/[0-9]/.test(e.key)) {
                e.preventDefault();
            }
        });
    });
}

// ===========================
// Form Validation
// ===========================

/**
 * Initializes Bootstrap form validation
 */
function initializeFormValidation() {
    const forms = document.querySelectorAll('form[novalidate]');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!this.checkValidity() === false) {
                e.preventDefault();
                e.stopPropagation();
            }
            this.classList.add('was-validated');
        });
    });
}

// ===========================
// Cart Operations
// ===========================

/**
 * Initialize cart update functionality
 */
function initializeCartUpdates() {
    // Update cart on quantity change
    const quantityForms = document.querySelectorAll('form[action*="update-cart"]');
    
    quantityForms.forEach(form => {
        const submitBtn = form.querySelector('button[type="submit"]');
        if (submitBtn) {
            submitBtn.addEventListener('click', function(e) {
                const quantity = form.querySelector('input[name="quantity"]').value;
                if (quantity <= 0) {
                    e.preventDefault();
                    showAlert('Please enter a valid quantity', 'danger');
                }
            });
        }
    });
}

// ===========================
// Confirmation Dialogs
// ===========================

/**
 * Initialize confirmation dialogs for delete actions
 */
function initializeConfirmations() {
    const deleteLinks = document.querySelectorAll('a[onclick*="confirm"]');
    
    deleteLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const confirmed = confirm('Are you sure you want to delete this item?');
            if (!confirmed) {
                e.preventDefault();
            }
        });
    });
}

// ===========================
// Smooth Scrolling
// ===========================

/**
 * Initialize smooth scrolling for anchor links
 */
function initializeSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href === '#') return;
            
            e.preventDefault();
            const target = document.querySelector(href);
            
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// ===========================
// Tooltips & Popovers
// ===========================

/**
 * Initialize Bootstrap tooltips
 */
function initializeTooltips() {
    // Initialize all tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// ===========================
// Alert System
// ===========================

/**
 * Display custom alert messages
 * @param {string} message - The message to display
 * @param {string} type - Alert type: success, danger, warning, info
 * @param {number} duration - Duration in milliseconds before auto-dismiss
 */
function showAlert(message, type = 'info', duration = 3000) {
    const alertContainer = document.querySelector('.container-fluid');
    
    const alertHTML = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    // Insert at the beginning of the container
    if (alertContainer) {
        alertContainer.insertAdjacentHTML('afterbegin', alertHTML);
        
        // Auto-dismiss after specified duration
        if (duration > 0) {
            setTimeout(() => {
                const alert = alertContainer.querySelector('.alert:first-child');
                if (alert) {
                    alert.classList.remove('show');
                    setTimeout(() => alert.remove(), 150);
                }
            }, duration);
        }
    }
}

// ===========================
// Checkout Helpers
// ===========================

/**
 * Format price with currency
 * @param {number} price - Price to format
 * @returns {string} Formatted price string
 */
function formatPrice(price) {
    return '₹' + parseFloat(price).toFixed(2);
}

/**
 * Calculate cart total
 * @returns {number} Total cart price
 */
function calculateCartTotal() {
    const cartItems = document.querySelectorAll('[data-item-total]');
    let total = 0;
    
    cartItems.forEach(item => {
        total += parseFloat(item.dataset.itemTotal) || 0;
    });
    
    return total;
}

// ===========================
// Product Filtering
// ===========================

/**
 * Filter products by category
 * @param {string} categoryId - Category ID to filter by
 */
function filterByCategory(categoryId) {
    if (categoryId) {
        window.location.href = `?category=${categoryId}`;
    }
}

// ===========================
// Search & Filter Live Update
// ===========================

/**
 * Initialize live search
 */
function initializeLiveSearch() {
    const searchInput = document.querySelector('input[name="search"]');
    
    if (searchInput) {
        searchInput.addEventListener('input', function(e) {
            const query = this.value.trim();
            
            // Update placeholder or do live search
            if (query.length > 2) {
                // Can add AJAX search here
                console.log('Searching for:', query);
            }
        });
    }
}

// ===========================
// Image Preview
// ===========================

/**
 * Preview image before upload
 * @param {Event} event - File input change event
 */
function previewImage(event) {
    const file = event.target.files[0];
    
    if (file) {
        const reader = new FileReader();
        
        reader.onload = function(e) {
            const preview = document.getElementById('preview');
            if (preview) {
                preview.src = e.target.result;
                preview.style.display = 'block';
            }
        };
        
        reader.readAsDataURL(file);
    }
}

// ===========================
// Utility Functions
// ===========================

/**
 * Check if device is mobile
 * @returns {boolean} True if mobile device
 */
function isMobileDevice() {
    return /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
}

/**
 * Debounce function to limit function calls
 * @param {Function} func - Function to debounce
 * @param {number} delay - Delay in milliseconds
 * @returns {Function} Debounced function
 */
function debounce(func, delay = 300) {
    let timeoutId;
    
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func.apply(this, args), delay);
    };
}

/**
 * Throttle function to limit function calls
 * @param {Function} func - Function to throttle
 * @param {number} limit - Limit in milliseconds
 * @returns {Function} Throttled function
 */
function throttle(func, limit = 300) {
    let inThrottle;
    
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// ===========================
// Loading Spinner
// ===========================

/**
 * Show loading spinner
 */
function showLoader() {
    const loader = document.getElementById('loader');
    if (loader) {
        loader.style.display = 'block';
    }
}

/**
 * Hide loading spinner
 */
function hideLoader() {
    const loader = document.getElementById('loader');
    if (loader) {
        loader.style.display = 'none';
    }
}

// ===========================
// Local Storage Helpers
// ===========================

/**
 * Save data to localStorage
 * @param {string} key - Storage key
 * @param {*} value - Value to store
 */
function saveToStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
        console.error('Failed to save to localStorage:', e);
    }
}

/**
 * Get data from localStorage
 * @param {string} key - Storage key
 * @returns {*} Stored value or null
 */
function getFromStorage(key) {
    try {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    } catch (e) {
        console.error('Failed to get from localStorage:', e);
        return null;
    }
}

/**
 * Remove data from localStorage
 * @param {string} key - Storage key
 */
function removeFromStorage(key) {
    try {
        localStorage.removeItem(key);
    } catch (e) {
        console.error('Failed to remove from localStorage:', e);
    }
}

// ===========================
// API Helpers (for future AJAX calls)
// ===========================

/**
 * Make AJAX GET request
 * @param {string} url - URL to request
 * @returns {Promise} Promise with response
 */
async function apiGet(url) {
    try {
        const response = await fetch(url, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Make AJAX POST request
 * @param {string} url - URL to request
 * @param {Object} data - Data to send
 * @returns {Promise} Promise with response
 */
async function apiPost(url, data) {
    try {
        const response = await fetch(url, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify(data)
        });
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Get CSRF token from cookies
 * @param {string} name - Cookie name
 * @returns {string} Cookie value
 */
function getCookie(name) {
    let cookieValue = null;
    
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    
    return cookieValue;
}

// ===========================
// Console Messages
// ===========================

console.log('%cE-Commerce Store', 'font-size: 20px; font-weight: bold; color: #007bff;');
console.log('%cWelcome to our store!', 'font-size: 14px; color: #666;');
