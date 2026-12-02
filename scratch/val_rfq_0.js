function filterRFQs(category) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    const cards = document.querySelectorAll('.rfq-card');
    cards.forEach(card => {
        if (category === 'all' || card.getAttribute('data-category') === category) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// REAL-TIME COUNTDOWN TICKER SIMULATION
document.addEventListener('DOMContentLoaded', function() {
    setInterval(function() {
        document.querySelectorAll('.countdown-val').forEach(el => {
            let h = parseInt(el.getAttribute('data-hours') || "3");
            let m = parseInt(el.getAttribute('data-mins') || "20");
            let parts = el.innerText.match(/(\d+)h\s*(\d+)m\s*(\d+)s/);
            if (parts) {
                let sec = parseInt(parts[3]) - 1;
                let min = parseInt(parts[2]);
                let hour = parseInt(parts[1]);
                if (sec < 0) { sec = 59; min--; }
                if (min < 0) { min = 59; hour--; }
                if (hour < 0) { hour = 4; min = 30; sec = 0; }
                el.innerText = (hour < 10 ? '0' + hour : hour) + 'h ' + (min < 10 ? '0' + min : min) + 'm ' + (sec < 10 ? '0' + sec : sec) + 's';
            }
        });
    }, 1000);

    // CYCLIC REAL-TIME MATCH BROADCASTS (FOMO TICKER)
    const matchAlerts = [
        "Verified Buyer from Dammam requested 5,000 MT 1509 Sella Basmati Rice. Instant WhatsApp alert sent to Elite tier!",
        "Government Tender Authority (Benin) active: 50,000 MT Sunflower Oil. Priority routing for Global Enterprise!",
        "Wholesaler from Hamburg requested 1,000 MT Cumin Seeds (Jeera). Bidding window closes in 3 hours!",
        "Institutional buyer from Jeddah requested 20,000 MT Milling Wheat. Lead unlocked by 2 verified exporters!",
        "Trading House from Lome, Togo deposited Escrow for 12,500 MT Sugar ICUMSA 45. Bidding closing soon!"
    ];
    let alertIdx = 0;
    const toast = document.getElementById('liveMatchToast');
    const toastTxt = document.getElementById('liveMatchText');

    function showToast() {
        if (!toast || !toastTxt) return;
        toastTxt.innerHTML = matchAlerts[alertIdx % matchAlerts.length];
        alertIdx++;
        toast.style.transform = 'translateY(0)';
        toast.style.opacity = '1';
        setTimeout(function() {
            toast.style.opacity = '0';
            toast.style.transform = 'translateY(160px)';
        }, 7000);
    }

    setTimeout(showToast, 3000);
    setInterval(showToast, 18000);
});