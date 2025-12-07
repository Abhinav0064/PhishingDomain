// Main application JavaScript
class PhishingDetector {
    constructor() {
        this.apiBase = window.location.origin;
        this.currentSection = 'home';
        this.isLoading = false;
        
        this.init();
    }
    
    init() {
        // Wait for DOM to be fully loaded
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => this.setupEventListeners());
        } else {
            this.setupEventListeners();
        }
        
        // Hide loading screen after a brief delay
        setTimeout(() => this.hideLoadingScreen(), 1500);
    }
    
    setupEventListeners() {
        // Navigation
        this.setupNavigation();
        
        // URL Detection Form
        this.setupURLForm();
        
        // Contact Form
        this.setupContactForm();
        
        // Mobile Menu
        this.setupMobileMenu();
        
        // Example buttons
        this.setupExampleButtons();
        
        // CTA buttons
        this.setupCTAButtons();
        
        // Scroll events
        this.setupScrollEvents();
        
        // Keyboard navigation
        this.setupKeyboardNavigation();
    }
    
    hideLoadingScreen() {
        const loadingScreen = document.getElementById('loading-screen');
        if (loadingScreen) {
            loadingScreen.classList.add('hidden');
            // Remove from DOM after transition
            setTimeout(() => {
                if (loadingScreen.parentNode) {
                    loadingScreen.parentNode.removeChild(loadingScreen);
                }
            }, 500);
        }
    }
    
    setupNavigation() {
        // Smooth scrolling for navigation links
        const navLinks = document.querySelectorAll('.nav-link, [data-section]');
        navLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = link.getAttribute('data-section') || link.getAttribute('href').substring(1);
                this.scrollToSection(section);
            });
        });
        
        // Footer navigation links
        const footerLinks = document.querySelectorAll('.footer-links a[data-section]');
        footerLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = link.getAttribute('data-section');
                this.scrollToSection(section);
            });
        });
    }
    
    setupURLForm() {
        const form = document.getElementById('url-form');
        const input = document.getElementById('url-input');
        const button = document.getElementById('analyze-btn');
        
        if (form && input && button) {
            form.addEventListener('submit', async (e) => {
                e.preventDefault();
                await this.analyzeURL();
            });
            
            // Real-time input validation
            input.addEventListener('input', () => {
                this.validateURLInput();
            });
            
            // Enter key handling
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    this.analyzeURL();
                }
            });
        }
    }
    
    setupContactForm() {
        const form = document.getElementById('contact-form');
        const submitBtn = document.getElementById('contact-submit-btn');
        
        if (form && submitBtn) {
            form.addEventListener('submit', async (e) => {
                e.preventDefault();
                await this.submitContactForm();
            });
            
            // Real-time validation for contact form
            const inputs = form.querySelectorAll('input, textarea');
            inputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateContactField(input);
                });
            });
        }
    }
    
    setupMobileMenu() {
        const hamburger = document.getElementById('hamburger');
        const navMenu = document.getElementById('nav-menu');
        
        if (hamburger && navMenu) {
            hamburger.addEventListener('click', () => {
                hamburger.classList.toggle('active');
                navMenu.classList.toggle('active');
            });
            
            // Close mobile menu when clicking on a link
            const navLinks = navMenu.querySelectorAll('.nav-link');
            navLinks.forEach(link => {
                link.addEventListener('click', () => {
                    hamburger.classList.remove('active');
                    navMenu.classList.remove('active');
                });
            });
            
            // Close mobile menu when clicking outside
            document.addEventListener('click', (e) => {
                if (!hamburger.contains(e.target) && !navMenu.contains(e.target)) {
                    hamburger.classList.remove('active');
                    navMenu.classList.remove('active');
                }
            });
        }
    }
    
    setupExampleButtons() {
        const exampleButtons = document.querySelectorAll('.example-btn');
        exampleButtons.forEach(button => {
            button.addEventListener('click', () => {
                const url = button.getAttribute('data-url');
                if (url) {
                    const urlInput = document.getElementById('url-input');
                    if (urlInput) {
                        urlInput.value = url;
                        this.analyzeURL();
                    }
                }
            });
        });
    }
    
    setupCTAButtons() {
        const ctaButtons = document.querySelectorAll('.cta-button[data-section]');
        ctaButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                e.preventDefault();
                const section = button.getAttribute('data-section');
                this.scrollToSection(section);
            });
        });
        
        // Learn more button
        const learnMoreBtn = document.getElementById('learn-more-btn');
        if (learnMoreBtn) {
            learnMoreBtn.addEventListener('click', () => {
                const aboutContent = document.querySelector('.about-content');
                if (aboutContent) {
                    aboutContent.scrollIntoView({ behavior: 'smooth' });
                }
            });
        }
    }
    
    setupScrollEvents() {
        let ticking = false;
        
        window.addEventListener('scroll', () => {
            if (!ticking) {
                requestAnimationFrame(() => {
                    this.updateActiveNavLink();
                    this.handleScrollAnimations();
                    ticking = false;
                });
                ticking = true;
            }
        });
    }
    
    setupKeyboardNavigation() {
        document.addEventListener('keydown', (e) => {
            // Escape key to close mobile menu
            if (e.key === 'Escape') {
                const hamburger = document.getElementById('hamburger');
                const navMenu = document.getElementById('nav-menu');
                if (hamburger && navMenu) {
                    hamburger.classList.remove('active');
                    navMenu.classList.remove('active');
                }
            }
        });
    }
    
    scrollToSection(sectionId) {
        const section = document.getElementById(sectionId);
        if (section) {
            const headerHeight = document.querySelector('.header').offsetHeight;
            const targetPosition = section.offsetTop - headerHeight - 20;
            
            window.scrollTo({
                top: targetPosition,
                behavior: 'smooth'
            });
            
            this.currentSection = sectionId;
            this.updateActiveNavLink();
        }
    }
    
    updateActiveNavLink() {
        const sections = document.querySelectorAll('.section');
        const navLinks = document.querySelectorAll('.nav-link');
        const headerHeight = document.querySelector('.header').offsetHeight;
        
        let currentSection = '';
        
        sections.forEach(section => {
            const rect = section.getBoundingClientRect();
            if (rect.top <= headerHeight + 100 && rect.bottom >= headerHeight + 100) {
                currentSection = section.id;
            }
        });
        
        navLinks.forEach(link => {
            const linkSection = link.getAttribute('data-section');
            if (linkSection === currentSection) {
                link.classList.add('active');
            } else {
                link.classList.remove('active');
            }
        });
    }
    
    handleScrollAnimations() {
        const elements = document.querySelectorAll('.info-card, .info-item, .result-card');
        
        elements.forEach(element => {
            const rect = element.getBoundingClientRect();
            const isVisible = rect.top < window.innerHeight && rect.bottom > 0;
            
            if (isVisible && !element.classList.contains('fade-in')) {
                element.classList.add('fade-in');
            }
        });
    }
    
    validateURLInput() {
        const input = document.getElementById('url-input');
        const button = document.getElementById('analyze-btn');
        
        if (input && button) {
            const url = input.value.trim();
            const isValid = url.length > 0;
            
            button.disabled = !isValid || this.isLoading;
            
            // Visual feedback
            if (url.length > 0) {
                input.classList.remove('error');
            }
        }
    }
    
    validateContactField(field) {
        const value = field.value.trim();
        const fieldType = field.type;
        let isValid = true;
        
        // Remove existing error styling
        field.classList.remove('error');
        
        // Basic validation
        if (field.hasAttribute('required') && !value) {
            isValid = false;
        }
        
        // Email validation
        if (fieldType === 'email' && value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(value)) {
                isValid = false;
            }
        }
        
        // Add error styling if invalid
        if (!isValid) {
            field.classList.add('error');
        }
        
        return isValid;
    }
    
    async analyzeURL() {
        const input = document.getElementById('url-input');
        const button = document.getElementById('analyze-btn');
        const resultsContainer = document.getElementById('results-container');
        
        if (!input || !button || !resultsContainer) {
            console.error('Missing required DOM elements for URL analysis');
            return;
        }
        
        const url = input.value.trim();
        if (!url) {
            this.showInputError('Please enter a URL');
            return;
        }
        
        // Set loading state
        this.setLoadingState(button, true);
        this.isLoading = true;
        
        // Clear previous results
        resultsContainer.innerHTML = '';
        
        try {
            const response = await fetch(`${this.apiBase}/predict`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ url })
            });
            
            if (!response.ok) {
                const errorText = await response.text();
                console.error(`API Error ${response.status}:`, errorText);
                throw new Error(`Server error (${response.status}). Please try again.`);
            }
            
            const result = await response.json();
            
            if (result.error) {
                throw new Error(result.error);
            }
            
            this.displayResult(result, resultsContainer);
            
        } catch (error) {
            console.error('URL analysis failed:', error);
            
            let errorMessage = 'Failed to analyze URL. Please try again.';
            
            // Provide more specific error messages
            if (error.message.includes('Failed to fetch')) {
                errorMessage = 'Unable to connect to the server. Please check your connection and try again.';
            } else if (error.message.includes('Server error')) {
                errorMessage = error.message;
            }
            
            this.displayError(errorMessage, resultsContainer);
        } finally {
            this.setLoadingState(button, false);
            this.isLoading = false;
        }
    }
    
    displayResult(result, container) {
        const isPhishing = result.prediction === 1;
        const resultClass = isPhishing ? 'phishing' : 'safe';
        const icon = isPhishing ? 'fa-exclamation-triangle' : 'fa-shield-check';
        const title = isPhishing ? 'Phishing Website Detected!' : 'Website is Safe';
        const confidence = Math.round(result.confidence);
        
        let description;
        if (isPhishing) {
            description = 'This URL appears to be a phishing website. It may be trying to steal your personal information. Avoid entering any sensitive data on this site.';
        } else {
            description = 'This URL appears to be legitimate and safe to visit. However, always exercise caution when entering personal information online.';
        }
        
        const resultHTML = `
            <div class="result-card ${resultClass}">
                <div class="result-icon">
                    <i class="fas ${icon}"></i>
                </div>
                <h3 class="result-title">${title}</h3>
                <div class="result-url">${this.escapeHtml(result.url)}</div>
                <div class="result-confidence">Confidence: ${confidence}%</div>
                <p class="result-description">${description}</p>
            </div>
        `;
        
        container.innerHTML = resultHTML;
        
        // Scroll to results
        setTimeout(() => {
            container.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }, 100);
    }
    
    displayError(message, container) {
        const errorHTML = `
            <div class="result-card phishing">
                <div class="result-icon">
                    <i class="fas fa-exclamation-circle"></i>
                </div>
                <h3 class="result-title">Analysis Failed</h3>
                <p class="result-description">${message}</p>
            </div>
        `;
        
        container.innerHTML = errorHTML;
    }
    
    async submitContactForm() {
        const form = document.getElementById('contact-form');
        const submitBtn = document.getElementById('contact-submit-btn');
        const messageDisplay = document.getElementById('contact-message-display');
        
        if (!form || !submitBtn || !messageDisplay) return;
        
        // Get form data
        const formData = new FormData(form);
        const data = {
            name: formData.get('name').trim(),
            email: formData.get('email').trim(),
            message: formData.get('message').trim()
        };
        
        // Validate form
        if (!this.validateContactForm(data)) {
            this.showContactMessage('Please fill in all fields correctly.', 'error', messageDisplay);
            return;
        }
        
        // Set loading state
        this.setLoadingState(submitBtn, true);
        
        try {
            const response = await fetch(`${this.apiBase}/contact`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const result = await response.json();
            
            if (result.error) {
                throw new Error(result.error);
            }
            
            // Success
            this.showContactMessage(result.message, 'success', messageDisplay);
            form.reset();
            
        } catch (error) {
            console.error('Contact form error:', error);
            this.showContactMessage('Failed to send message. Please try again.', 'error', messageDisplay);
        } finally {
            this.setLoadingState(submitBtn, false);
        }
    }
    
    validateContactForm(data) {
        // Check required fields
        if (!data.name || !data.email || !data.message) {
            return false;
        }
        
        // Validate email
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(data.email)) {
            return false;
        }
        
        return true;
    }
    
    showContactMessage(message, type, container) {
        container.textContent = message;
        container.className = `form-message ${type} show`;
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            container.classList.remove('show');
        }, 5000);
    }
    
    showInputError(message) {
        const input = document.getElementById('url-input');
        if (input) {
            input.classList.add('error');
            
            // Create or update error message
            let errorElement = input.parentNode.querySelector('.error-message');
            if (!errorElement) {
                errorElement = document.createElement('div');
                errorElement.className = 'error-message';
                input.parentNode.appendChild(errorElement);
            }
            
            errorElement.textContent = message;
            
            // Remove error after 3 seconds
            setTimeout(() => {
                input.classList.remove('error');
                if (errorElement) {
                    errorElement.remove();
                }
            }, 3000);
        }
    }
    
    setLoadingState(button, loading) {
        if (loading) {
            button.classList.add('loading');
            button.disabled = true;
        } else {
            button.classList.remove('loading');
            button.disabled = false;
        }
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    // Utility method to check if device supports touch
    isTouchDevice() {
        return 'ontouchstart' in window || navigator.maxTouchPoints > 0;
    }
    
    // Utility method to debounce function calls
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
    
    // Utility method to throttle function calls
    throttle(func, limit) {
        let inThrottle;
        return function(...args) {
            if (!inThrottle) {
                func.apply(this, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        };
    }
}

// Performance optimization: lazy load animations
const observerOptions = {
    root: null,
    rootMargin: '0px 0px -100px 0px',
    threshold: 0.1
};

const animationObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('fade-in');
            animationObserver.unobserve(entry.target);
        }
    });
}, observerOptions);

// Observe elements that should animate on scroll
document.addEventListener('DOMContentLoaded', () => {
    const animatedElements = document.querySelectorAll(
        '.info-card, .info-item, .feature-item, .contact-card'
    );
    
    animatedElements.forEach(el => {
        animationObserver.observe(el);
    });
});

// Error handling for unhandled promise rejections
window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event.reason);
    // Prevent the default browser handling
    event.preventDefault();
});

// Initialize the application
const app = new PhishingDetector();

// Export for potential use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = PhishingDetector;
}

// Global error handler
window.onerror = function(message, source, lineno, colno, error) {
    console.error('JavaScript error:', { message, source, lineno, colno, error });
    return false;
};

// Service worker registration for offline functionality (optional)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        // Uncomment if you want to add a service worker
        // navigator.serviceWorker.register('/sw.js')
        //     .then(registration => console.log('SW registered:', registration))
        //     .catch(error => console.log('SW registration failed:', error));
    });
}
