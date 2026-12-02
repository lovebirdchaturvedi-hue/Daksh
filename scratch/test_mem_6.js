function verifyManualPayment() {
    if (selectedPlan && (selectedPlan.inr === 30000 || selectedPlan.name.includes('New Exporter'))) {
        window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have made the UPI payment of ₹30,000 for the New Exporter Training Plan. Here is my transaction screenshot.');
    } else {
        window.location.href = 'https://wa.me/919990332340?text=I%20have%20made%20the%20Manual%20UPI%20payment.%20Here%20is%20the%20screenshot.';
    }
}