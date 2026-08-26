(function () {
    'use strict';

    const form = document.getElementById('signupForm');
    const fullNameInput = document.getElementById('fullName');
    const emailInput = document.getElementById('email');
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirmPassword');
    const termsInput = document.getElementById('terms');
    const submitBtn = form.querySelector('.login-btn');
    const successMessage = document.getElementById('successMessage');

    const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    function setError(input, errorEl, message) {
        errorEl.textContent = message;
        input.classList.toggle('has-error', Boolean(message));
    }

    function validateFullName() {
        const value = fullNameInput.value.trim();
        if (!value) {
            setError(fullNameInput, document.getElementById('fullNameError'), 'Please enter your full name.');
            return false;
        }
        if (value.length < 2) {
            setError(fullNameInput, document.getElementById('fullNameError'), 'Name must be at least 2 characters.');
            return false;
        }
        setError(fullNameInput, document.getElementById('fullNameError'), '');
        return true;
    }

    function validateEmail() {
        const value = emailInput.value.trim();
        if (!value) {
            setError(emailInput, document.getElementById('emailError'), 'Please enter your email address.');
            return false;
        }
        if (!EMAIL_RE.test(value)) {
            setError(emailInput, document.getElementById('emailError'), 'Please enter a valid email address.');
            return false;
        }
        setError(emailInput, document.getElementById('emailError'), '');
        return true;
    }

    function validatePassword() {
        const value = passwordInput.value;
        if (!value) {
            setError(passwordInput, document.getElementById('passwordError'), 'Please enter a password.');
            return false;
        }
        if (value.length < 8) {
            setError(passwordInput, document.getElementById('passwordError'), 'Password must be at least 8 characters.');
            return false;
        }
        setError(passwordInput, document.getElementById('passwordError'), '');
        return true;
    }

    function validateConfirmPassword() {
        const value = confirmPasswordInput.value;
        if (!value) {
            setError(confirmPasswordInput, document.getElementById('confirmPasswordError'), 'Please confirm your password.');
            return false;
        }
        if (value !== passwordInput.value) {
            setError(confirmPasswordInput, document.getElementById('confirmPasswordError'), 'Passwords do not match.');
            return false;
        }
        setError(confirmPasswordInput, document.getElementById('confirmPasswordError'), '');
        return true;
    }

    function validateTerms() {
        const errorEl = document.getElementById('termsError');
        if (!termsInput.checked) {
            errorEl.textContent = 'You must agree to the Terms & Privacy Policy.';
            return false;
        }
        errorEl.textContent = '';
        return true;
    }

    function setupPasswordToggle(toggleId, inputEl) {
        const toggle = document.getElementById(toggleId);
        if (!toggle) return;
        toggle.addEventListener('click', function () {
            const isPassword = inputEl.type === 'password';
            inputEl.type = isPassword ? 'text' : 'password';
            toggle.classList.toggle('active', isPassword);
            toggle.setAttribute('aria-label', isPassword ? 'Hide password' : 'Show password');
        });
    }

    setupPasswordToggle('passwordToggle', passwordInput);
    setupPasswordToggle('confirmPasswordToggle', confirmPasswordInput);

    fullNameInput.addEventListener('blur', validateFullName);
    emailInput.addEventListener('blur', validateEmail);
    passwordInput.addEventListener('blur', validatePassword);
    confirmPasswordInput.addEventListener('blur', validateConfirmPassword);
    termsInput.addEventListener('change', validateTerms);

    form.addEventListener('submit', function (event) {
        event.preventDefault();

        const validations = [
            validateFullName(),
            validateEmail(),
            validatePassword(),
            validateConfirmPassword(),
            validateTerms()
        ];

        if (validations.includes(false)) {
            return;
        }

        submitBtn.classList.add('loading');
        submitBtn.disabled = true;

        // Simulated network request — replace with a real sign-up API call.
        setTimeout(function () {
            submitBtn.classList.remove('loading');
            form.style.display = 'none';
            successMessage.classList.add('visible');
        }, 1200);
    });
})();
