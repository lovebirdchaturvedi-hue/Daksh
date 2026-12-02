// Intersection Observer for WOW Animations
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-up-active');
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('section, .glass-card, .g-card').forEach(el => {
        el.classList.add('fade-up-init');
        observer.observe(el);
    });