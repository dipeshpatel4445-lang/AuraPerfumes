// Aura Perfumes - Main Interactive JavaScript

document.addEventListener('DOMContentLoaded', function () {

    // 1. Navbar Scroll Effect (Background changes on scroll)
    const header = document.querySelector('.site-header');
    if (header) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 50) {
                header.style.boxShadow = '0 4px 20px rgba(0, 0, 0, 0.08)';
            } else {
                header.style.boxShadow = 'none';
            }
        });
    }

    // 2. Confirm before deleting/removing an item from Cart
    const removeButtons = document.querySelectorAll('.btn-remove-item');
    removeButtons.forEach(button => {
        button.addEventListener('click', function (e) {
            const confirmDelete = confirm('Are you sure you want to remove this perfume from your bag?');
            if (!confirmDelete) {
                e.preventDefault();
            }
        });
    });

    // 3. Smooth Quantity Increment / Decrement Visual Effect
    const qtyCount = document.querySelectorAll('.qty-count');
    qtyCount.forEach(count => {
        count.addEventListener('change', function () {
            this.style.transform = 'scale(1.2)';
            setTimeout(() => {
                this.style.transform = 'scale(1)';
            }, 200);
        });
    });

    // 4. Auto-hide Alert Messages after 4 seconds
    const alerts = document.querySelectorAll('.alert-message');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 4000);
    });

});