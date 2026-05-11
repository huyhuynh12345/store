/* Store Auth Pages
   Copy this file to: first_project/static/js/auth-pages.js
*/
(function () {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    function getErrorElement(input) {
        const formGroup = input.closest('.form-group');
        if (formGroup) {
            return formGroup.querySelector('.form-error');
        }

        const form = input.closest('form');
        return form ? form.querySelector(`#${input.name}Error`) : null;
    }

    function setError(input, message) {
        const formGroup = input.closest('.form-group');
        const error = getErrorElement(input);

        if (formGroup) {
            formGroup.classList.toggle('has-error', Boolean(message));
        }

        if (error) {
            error.textContent = message || '';
        }
    }

    function validateInput(input, form) {
        const label = input.closest('.form-group')?.querySelector('label')?.textContent?.trim() || 'Trường này';
        const value = input.value.trim();

        if (input.type === 'checkbox') {
            if (input.required && !input.checked) {
                const termsLabel = input.closest('.terms-check');
                if (termsLabel) termsLabel.classList.add('has-error');
                const error = form.querySelector('#termsError');
                if (error) error.textContent = 'Bạn cần đồng ý điều khoản để tiếp tục.';
                return false;
            }

            const termsLabel = input.closest('.terms-check');
            if (termsLabel) termsLabel.classList.remove('has-error');
            const error = form.querySelector('#termsError');
            if (error) error.textContent = '';
            return true;
        }

        if (input.required && !value) {
            setError(input, `${label} không được để trống.`);
            return false;
        }

        if (input.type === 'email' && value && !emailRegex.test(value)) {
            setError(input, 'Email chưa đúng định dạng.');
            return false;
        }

        if (input.minLength > 0 && value.length < input.minLength) {
            setError(input, `${label} cần tối thiểu ${input.minLength} ký tự.`);
            return false;
        }

        const matchTargetId = input.dataset.match;
        if (matchTargetId) {
            const target = form.querySelector(`#${matchTargetId}`);
            if (target && value !== target.value.trim()) {
                setError(input, 'Mật khẩu nhập lại chưa khớp.');
                return false;
            }
        }

        setError(input, '');
        return true;
    }

    function validateForm(form) {
        const fields = Array.from(form.querySelectorAll('input[required], input[data-match]'));
        return fields.every((input) => validateInput(input, form));
    }

    document.querySelectorAll('[data-toggle-password]').forEach((button) => {
        button.addEventListener('click', () => {
            const input = button.parentElement.querySelector('input');
            if (!input) return;

            const shouldShow = input.type === 'password';
            input.type = shouldShow ? 'text' : 'password';
            button.classList.toggle('is-visible', shouldShow);
        });
    });

    document.querySelectorAll('.auth-form').forEach((form) => {
        form.querySelectorAll('input').forEach((input) => {
            input.addEventListener('input', () => validateInput(input, form));
            input.addEventListener('blur', () => validateInput(input, form));
        });

        form.addEventListener('submit', (event) => {
            const isValid = validateForm(form);
            const button = form.querySelector('.auth-btn');
            const success = form.querySelector('.auth-success');
            const isDemo = form.dataset.demo === 'true';

            if (!isValid) {
                event.preventDefault();
                return;
            }

            if (!isDemo) {
                if (button) button.classList.add('is-loading');
                return;
            }

            event.preventDefault();
            if (button) button.classList.add('is-loading');
            if (success) success.classList.remove('is-visible');

            window.setTimeout(() => {
                if (button) button.classList.remove('is-loading');
                if (!success) return;

                const formId = form.getAttribute('id');
                const messages = {
                    loginForm: 'Đăng nhập hợp lệ. Khi nối backend, chuyển hướng người dùng ở đây.',
                    registerForm: 'Tài khoản mẫu đã được tạo. Backend sẽ xử lý lưu tài khoản thật.',
                    forgotForm: 'Nếu email tồn tại, hệ thống sẽ gửi liên kết khôi phục mật khẩu.'
                };

                success.textContent = messages[formId] || 'Biểu mẫu hợp lệ.';
                success.classList.add('is-visible');
            }, 650);
        });
    });
})();
