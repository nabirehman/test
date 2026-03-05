/**
 * Form validation utilities
 * Author: Nabi Rahman (SU-23-01-002-050)
 */

// Email validation
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Phone number validation (simple)
function isValidPhone(phone) {
    const re = /^[\d\s\-\+\(\)]{10,}$/;
    return re.test(phone);
}

// Password strength check
function checkPasswordStrength(password) {
    let strength = 0;
    
    if (password.length >= 8) strength++;
    if (password.match(/[a-z]+/)) strength++;
    if (password.match(/[A-Z]+/)) strength++;
    if (password.match(/[0-9]+/)) strength++;
    if (password.match(/[$@#&!]+/)) strength++;
    
    return strength;
}

// Show password strength indicator
function updatePasswordStrength(password) {
    const strength = checkPasswordStrength(password);
    const meter = document.getElementById('password-strength');
    
    if (meter) {
        meter.className = 'strength-meter';
        if (strength <= 2) {
            meter.style.width = '33%';
            meter.style.backgroundColor = '#ef4444';
            meter.textContent = 'Weak';
        } else if (strength <= 4) {
            meter.style.width = '66%';
            meter.style.backgroundColor = '#f59e0b';
            meter.textContent = 'Medium';
        } else {
            meter.style.width = '100%';
            meter.style.backgroundColor = '#10b981';
            meter.textContent = 'Strong';
        }
    }
}

// Form validation for registration
function validateRegistration(form) {
    const name = form.querySelector('[name="name"]').value;
    const email = form.querySelector('[name="email"]').value;
    const password = form.querySelector('[name="password"]').value;
    let errors = [];
    
    if (!name || name.length < 3) {
        errors.push('Name must be at least 3 characters');
    }
    
    if (!isValidEmail(email)) {
        errors.push('Please enter a valid email address');
    }
    
    if (!password || password.length < 6) {
        errors.push('Password must be at least 6 characters');
    }
    
    return errors;
}

// Form validation for contact
function validateContact(form) {
    const name = form.querySelector('[name="name"]').value;
    const email = form.querySelector('[name="email"]').value;
    const message = form.querySelector('[name="message"]').value;
    let errors = [];
    
    if (!name) errors.push('Name is required');
    if (!isValidEmail(email)) errors.push('Valid email is required');
    if (!message || message.length < 10) {
        errors.push('Message must be at least 10 characters');
    }
    
    return errors;
}

// Display validation errors
function showErrors(errors, form) {
    // Remove existing error container
    const oldError = form.querySelector('.error-container');
    if (oldError) oldError.remove();
    
    if (errors.length > 0) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-container';
        errorDiv.style.cssText = `
            background: #fee2e2;
            color: #ef4444;
            padding: 1rem;
            border-radius: 5px;
            margin-bottom: 1rem;
        `;
        
        errorDiv.innerHTML = '<ul>' + errors.map(e => `<li>${e}</li>`).join('') + '</ul>';
        form.insertBefore(errorDiv, form.firstChild);
        
        return false;
    }
    
    return true;
}

// Attach validation to forms
document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.querySelector('form[action*="register"]');
    const contactForm = document.querySelector('form[action*="contact"]');
    
    if (registerForm) {
        registerForm.addEventListener('submit', function(e) {
            const errors = validateRegistration(this);
            if (!showErrors(errors, this)) {
                e.preventDefault();
            }
        });
        
        // Password strength meter
        const passwordInput = registerForm.querySelector('[name="password"]');
        if (passwordInput) {
            passwordInput.addEventListener('input', function() {
                updatePasswordStrength(this.value);
            });
        }
    }
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            const errors = validateContact(this);
            if (!showErrors(errors, this)) {
                e.preventDefault();
            }
        });
    }
});