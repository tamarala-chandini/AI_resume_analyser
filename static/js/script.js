document.addEventListener('DOMContentLoaded', function () {
    const overlay = document.getElementById('loadingOverlay');
    const forms = document.querySelectorAll('form.ai-form');

    forms.forEach(function (form) {
        form.addEventListener('submit', function () {
            if (overlay) {
                overlay.style.display = 'flex';
            }
        });
    });
});