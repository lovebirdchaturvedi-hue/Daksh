function openVerificationModal(name, scope, kycId, ports, date) {
    document.getElementById('verifModalEntity').innerText = name || "Verified Entity";
    document.getElementById('verifModalScope').innerText = scope || "Agri & Industrial Products";
    document.getElementById('verifModalId').innerText = kycId || "APD-KYC-" + Math.floor(10000 + Math.random()*90000);
    document.getElementById('verifModalPorts').innerText = ports || "Nhava Sheva (JNPT), Mundra, Jebel Ali";
    document.getElementById('verifModalTime').innerText = (date || "23-Oct-2026") + " | 09:30:14 UTC";
    document.getElementById('digitalVerificationModal').style.display = 'flex';
}
function closeVerificationModal() {
    document.getElementById('digitalVerificationModal').style.display = 'none';
}

// Automated Match Intelligence Toast Simulation
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        const toast = document.getElementById('matchAlertToast');
        if (toast) {
            toast.style.transform = 'translateY(0)';
            toast.style.opacity = '1';
            setTimeout(function() {
                toast.style.opacity = '0';
                toast.style.transform = 'translateY(150px)';
            }, 8000);
        }
    }, 3500);
});