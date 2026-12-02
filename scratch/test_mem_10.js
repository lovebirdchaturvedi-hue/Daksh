function toggleWaHub() {
        const hub = document.getElementById('waHub');
        hub.classList.toggle('active');
    }

    // Auto-detect GeoIP and switch to USD if outside India
    document.addEventListener("DOMContentLoaded", () => {
        fetch('https://ipapi.co/json/')
            .then(res => res.json())
            .then(data => {
                if (data.country_code && data.country_code !== 'IN') {
                    if (typeof currentCurrency !== 'undefined' && currentCurrency === 'INR' && typeof toggleCurrency === 'function') {
                        // Switch knob and prices to USD
                        toggleCurrency();
                    }
                }
            })
            .catch(err => console.log('GeoIP detection failed'));

        // Exit Intent Popup Logic
        let hasShownExitIntent = false;

        // Desktop Exit Intent
        document.addEventListener('mouseleave', (e) => {
            if (e.clientY < 0 && !hasShownExitIntent) {
                showExitIntent();
            }
        });

        // Mobile Exit Intent (Fast scroll up)
        let lastScrollTop = window.scrollY || document.documentElement.scrollTop;
        let lastScrollTime = Date.now();
        
        window.addEventListener('scroll', () => {
            if (hasShownExitIntent) return;
            let currentScrollTop = window.scrollY || document.documentElement.scrollTop;
            let currentTime = Date.now();
            let timeDiff = currentTime - lastScrollTime;
            let scrollDiff = lastScrollTop - currentScrollTop;

            // If scrolling UP fast (> 100px in < 200ms)
            if (scrollDiff > 100 && timeDiff < 200) {
                showExitIntent();
            }
            
            lastScrollTop = currentScrollTop;
            lastScrollTime = currentTime;
        }, { passive: true });

        // Timer Fallback (Show after 60s if not shown)
        setTimeout(() => {
            if (!hasShownExitIntent) {
                showExitIntent();
            }
        }, 60000);

        function showExitIntent() {
            // Check session storage to not annoy users
            if (sessionStorage.getItem('exitIntentShown')) return;
            
            document.getElementById('exitIntentModal').style.display = 'flex';
            hasShownExitIntent = true;
            sessionStorage.setItem('exitIntentShown', 'true');
        }
    });

    window.addEventListener('DOMContentLoaded', () => {
        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('buy') === '3') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers', 59, 4999);
            }, 500);
        } else if (urlParams.get('plan') === 'verified-supplier') {
            setTimeout(() => {
                initiatePayment('Verified Supplier', 299, 24900);
            }, 500);
        } else if (urlParams.get('plan') === 'elite-corridor') {
            setTimeout(() => {
                initiatePayment('Elite Corridor', 999, 79900);
            }, 500);
        } else if (urlParams.get('plan') === 'global-enterprise') {
            setTimeout(() => {
                initiatePayment('Global Enterprise', 2499, 199000);
            }, 500);
        } else if (urlParams.get('plan') === 'new-exporter' || urlParams.get('buy') === 'new-exporter') {
            setTimeout(() => {
                const method = urlParams.get('method') || 'razorpay';
                initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000, method);
            }, 500);
        }
    });