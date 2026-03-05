/**
 * JavaScript file for School Website
 * Author: Nabi Rahman (SU-23-01-002-050)
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('School website loaded!');
    
    // Initialize gallery filters
    initGalleryFilters();
    
    // Add hover effects
    addHoverEffects();
});

// Gallery filter functionality
function initGalleryFilters() {
    const filterButtons = document.querySelectorAll('[onclick^="filterGallery"]');
    
    filterButtons.forEach(button => {
        const originalClick = button.onclick;
        button.onclick = function(e) {
            if (originalClick) originalClick.call(this, e);
            
            // Update button styles
            filterButtons.forEach(btn => {
                btn.classList.remove('btn-primary');
                btn.classList.add('btn-outline');
            });
            this.classList.add('btn-primary');
            this.classList.remove('btn-outline');
        };
    });
}

// Add hover effects to feature cards
function addHoverEffects() {
    const cards = document.querySelectorAll('.feature-card, .project-card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

// Admission form validation
function validateAdmissionForm() {
    const form = document.querySelector('.admission-form');
    if (!form) return true;
    
    const requiredFields = form.querySelectorAll('[required]');
    let isValid = true;
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.style.borderColor = '#ef4444';
            isValid = false;
        } else {
            field.style.borderColor = '#ddd';
        }
    });
    
    if (!isValid) {
        alert('Please fill in all required fields');
    }
    
    return isValid;
}

// Print page function
function printPage() {
    window.print();
}

// Toggle FAQ answers (if you add FAQ section)
function toggleFAQ(id) {
    const answer = document.getElementById('faq-' + id);
    if (answer.style.display === 'none') {
        answer.style.display = 'block';
    } else {
        answer.style.display = 'none';
    }
}

// Countdown timer for events (if needed)
function updateCountdown() {
    const eventDate = new Date('March 15, 2024 09:00:00').getTime();
    const now = new Date().getTime();
    const distance = eventDate - now;
    
    if (distance > 0) {
        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        
        const countdownEl = document.getElementById('countdown');
        if (countdownEl) {
            countdownEl.innerHTML = `${days}d ${hours}h remaining`;
        }
    }
}

// Run countdown if element exists
if (document.getElementById('countdown')) {
    setInterval(updateCountdown, 1000);
}