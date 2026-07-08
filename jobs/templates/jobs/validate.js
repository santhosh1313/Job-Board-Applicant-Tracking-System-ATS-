document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('applyForm');
    if (!form) return;

    const emailInput = form.querySelector('#id_email');
    const phoneInput = form.querySelector('#id_phone');
    const skillsInput = form.querySelector('#id_skills');
    const skillCharCount = document.getElementById('skillCharCount');

    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const phonePattern = /^\+?[0-9\s\-()]{7,15}$/;

    function toggleValidity(input, isValid) {
        input.classList.toggle('is-valid', isValid);
        input.classList.toggle('is-invalid', !isValid);
    }

    function validateEmail() {
        const valid = emailPattern.test(emailInput.value.trim());
        toggleValidity(emailInput, valid);
        return valid;
    }

    function validatePhone() {
        const valid = phonePattern.test(phoneInput.value.trim());
        toggleValidity(phoneInput, valid);
        return valid;
    }

    function updateSkillCount() {
        const len = skillsInput.value.length;
        skillCharCount.textContent = len;
        const valid = len > 0 && len <= 200;
        toggleValidity(skillsInput, valid);
        return valid;
    }

    emailInput.addEventListener('input', validateEmail);
    phoneInput.addEventListener('input', validatePhone);
    skillsInput.addEventListener('input', updateSkillCount);
    updateSkillCount();

    form.addEventListener('submit', function (e) {
        const requiredFields = [
            form.querySelector('#id_full_name'),
            emailInput, phoneInput, skillsInput
        ];
        let allValid = true;

        requiredFields.forEach(function (field) {
            if (!field.value.trim()) {
                toggleValidity(field, false);
                allValid = false;
            }
        });

        if (!validateEmail()) allValid = false;
        if (!validatePhone()) allValid = false;
        if (!updateSkillCount()) allValid = false;

        if (!allValid) {
            e.preventDefault();
            e.stopPropagation();
        }
    });
});