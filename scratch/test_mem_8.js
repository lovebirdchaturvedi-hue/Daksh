let currentCurrency = 'INR';
    let selectedPlan = { name: '', usd: 0, inr: 0 };

    function toggleCurrency() {
        currentCurrency = currentCurrency === 'USD' ? 'INR' : 'USD';
        const knob = document.getElementById('toggle-knob');
        const lUSD = document.getElementById('label-usd');
        const lINR = document.getElementById('label-inr');
        
        document.body.classList.remove('currency-inr', 'currency-usd');
        document.body.classList.add(currentCurrency === 'INR' ? 'currency-inr' : 'currency-usd');

        if (currentCurrency === 'INR') {
            knob.style.left = '32px';
            lINR.style.opacity = '1';
            lINR.style.fontWeight = '700';
            lINR.style.color = 'var(--gold)';
            lUSD.style.opacity = '0.6';
            lUSD.style.fontWeight = '400';
            lUSD.style.color = '#fff';
        } else {
            knob.style.left = '2px';
            lUSD.style.opacity = '1';
            lUSD.style.fontWeight = '700';
            lUSD.style.color = 'var(--gold)';
            lINR.style.opacity = '0.6';
            lINR.style.fontWeight = '400';
            lINR.style.color = '#fff';
        }
    }

    
    function generateInvoice() {
        if (!selectedPlan) { alert('Please select a plan first'); return; }
        const usdAmt = selectedPlan.usd;
        const planName = encodeURIComponent(selectedPlan.name);
        window.open(`/invoice.html?amount=${usdAmt}&plan=${planName}`, '_blank');
    }

    function initiatePayment(planName, usd, inr, preferredMethod) {
        selectedPlan = { name: planName, usd, inr };
        
        // Handle INR-only New Exporter Plan
        const tabPayPal = document.getElementById('tab-paypal');
        if (inr === 30000 || planName.includes('New Exporter')) {
            if (tabPayPal) tabPayPal.style.display = 'none';
            currentCurrency = 'INR';
        } else {
            if (tabPayPal) tabPayPal.style.display = 'inline-block';
        }
        
        let usdEquiv = 0;
        if (inr === 59000) usdEquiv = 499;
        else if (inr === 168000) usdEquiv = 2000;
        else if (inr === 294000) usdEquiv = 3500;
        else usdEquiv = usd;

        document.getElementById('modalPlanName').innerText = planName;
        document.getElementById('modalPriceUSD').innerText = '$' + usd.toLocaleString();
        document.getElementById('modalPriceINR').innerText = '₹' + inr.toLocaleString();
        document.getElementById('modalPriceINRManual').innerText = '₹' + inr.toLocaleString();
        if(document.getElementById('modalPriceRazorpay')) {
            if (currentCurrency === 'USD') {
                document.getElementById('modalPriceRazorpay').innerText = '$' + usd.toLocaleString();
            } else {
                document.getElementById('modalPriceRazorpay').innerText = '₹' + inr.toLocaleString();
            }
        }
        document.getElementById('modalPriceUSDEquiv').innerText = '$' + usdEquiv.toLocaleString() + '.00';
        
        document.getElementById("paymentModal").style.display = "flex";
        
        if (preferredMethod) {
            switchPayment(preferredMethod);
        } else if (currentCurrency === 'INR') { 
            switchPayment('razorpay'); 
        } else { 
            switchPayment('paypal'); 
        }
        
        renderPayPal(usd, planName, "paypalButtons");
        if (usdEquiv > 0) { renderPayPal(usdEquiv, planName + " (INR Base)", "paypalButtonsINR"); }
    }

    function switchPayment(method) {
        const tPayPal = document.getElementById('tab-paypal');
        const tQR = document.getElementById('tab-qr');
        const tManual = document.getElementById('tab-manual');
        const sPayPal = document.getElementById('paypalSection');
        const sQR = document.getElementById('qrSection');
        const sManual = document.getElementById('manualSection');
        
        const tRazorpay = document.getElementById('tab-razorpay');
        const sRazorpay = document.getElementById('razorpaySection');
        
        tPayPal.style.background = 'transparent'; tPayPal.style.color = '#94a3b8';
        if(tRazorpay) { tRazorpay.style.background = 'transparent'; tRazorpay.style.color = '#94a3b8'; }
        tQR.style.background = 'transparent'; tQR.style.color = '#94a3b8';
        tManual.style.background = 'transparent'; tManual.style.color = '#94a3b8';
        
        sPayPal.style.display = 'none';
        if(sRazorpay) { sRazorpay.style.display = 'none'; }
        sQR.style.display = 'none';
        sManual.style.display = 'none';

        if (method === 'paypal') {
            tPayPal.style.background = 'var(--gold)'; tPayPal.style.color = 'black';
            sPayPal.style.display = 'block';
        } else if (method === 'razorpay') {
            if(tRazorpay) { tRazorpay.style.background = 'var(--gold)'; tRazorpay.style.color = 'black'; }
            if(sRazorpay) { sRazorpay.style.display = 'block'; }
        } else if (method === 'qr') {
            tQR.style.background = 'var(--gold)'; tQR.style.color = 'black';
            sQR.style.display = 'block';
        } else {
            tManual.style.background = 'var(--gold)'; tManual.style.color = 'black';
            sManual.style.display = 'block';
        }
    }

    function renderPayPal(amount, planName, containerId) {
        const container = document.getElementById(containerId);
        if (!container) return;
        container.innerHTML = "";
        setTimeout(function () {
            paypal.Buttons({
                createOrder: function (data, actions) {
                    return actions.order.create({
                        purchase_units: [{
                            description: planName + " – APD Global Trade",
                            amount: { currency_code: "USD", value: amount.toFixed(2) }
                        }]
                    });
                },
                onApprove: function (data, actions) {
                    return actions.order.capture().then(function () {
                        if (planName.includes('Trial')) {
                            let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(planName) + '%20plan.%20Please%20send%20me%20the%20details.';
                            window.location.href = redirectUrl;
                        } else {
                            window.location.href = "/payment-status.html";
                        }
                    });
                }
            }).render("#" + containerId);
        }, 400);
    }

    
    async function initiateRazorpay() {
        const btn = document.getElementById('razorpayBtn');
        const err = document.getElementById('razorpayError');
        btn.innerText = 'Processing...';
        btn.disabled = true;
        err.style.display = 'none';

        try {
            // 1. Create Order
            const amt = currentCurrency === 'USD' ? selectedPlan.usd : selectedPlan.inr;
            const res = await fetch('/api/razorpay-create-order', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ amount: amt, currency: currentCurrency })
            });
            const data = await res.json();

            if (!res.ok || !data.id) {
                throw new Error(data.error || 'Failed to create Razorpay order');
            }

            // 2. Open Razorpay Checkout
            var options = {
                "key": data.key_id || "rzp_test_TMQmeVth3hlUux",
                "amount": data.amount,
                "currency": data.currency,
                "name": "APD Global Trade",
                "description": selectedPlan.name,
                "order_id": data.id,
                "handler": async function (response) {
                    try {
                        const verifyRes = await fetch('/api/razorpay-verify', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                razorpay_order_id: response.razorpay_order_id,
                                razorpay_payment_id: response.razorpay_payment_id,
                                razorpay_signature: response.razorpay_signature
                            })
                        });
                        const verifyData = await verifyRes.json();
                        if (verifyData.success) {
                            if (selectedPlan.name.includes('New Exporter') || selectedPlan.inr === 30000) {
                                let redirectUrl = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have successfully paid ₹30,000 for the New Exporter Complete Training & Document Assistance Plan. Please start my onboarding.');
                                window.location.href = redirectUrl;
                            } else if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }
                        } else {
                            err.innerText = 'Payment verification failed.';
                            err.style.display = 'block';
                        }
                    } catch(e) {
                        err.innerText = 'Error verifying payment.';
                        err.style.display = 'block';
                    }
                },
                "theme": {
                    "color": "#3399cc"
                }
            };
            var rzp1 = new Razorpay(options);
            rzp1.on('payment.failed', function (response){
                err.innerText = 'Payment failed: ' + response.error.description;
                err.style.display = 'block';
                btn.innerText = 'PAY VIA RAZORPAY';
                btn.disabled = false;
            });
            rzp1.open();
            
            // Re-enable button after opening modal
            btn.innerText = 'PAY VIA RAZORPAY';
            btn.disabled = false;
        } catch(e) { 
            err.innerText = e.message || 'Network error.'; 
            err.style.display = 'block'; 
            btn.innerText = 'PAY VIA RAZORPAY'; 
            btn.disabled = false; 
        }
    }

    async function initiatePhonePe() {
        const btn = document.getElementById('phonepeBtn');
        const err = document.getElementById('phonepeError');
        btn.innerText = 'Initializing...';
        btn.disabled = true;
        try {
            const res = await fetch('/api/phonepe-init', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ amount: selectedPlan.inr, planName: selectedPlan.name })
            });
            const data = await res.json();
            if (data.success && data.url) { window.location.href = data.url; } 
            else { err.innerText = data.error || 'Failed.'; err.style.display = 'block'; btn.innerText = 'PAY VIA PHONEPE'; btn.disabled = false; }
        } catch(e) { err.innerText = 'Network error.'; err.style.display = 'block'; btn.innerText = 'PAY VIA PHONEPE'; btn.disabled = false; }
    }

    function closeModal() { document.getElementById("paymentModal").style.display = "none"; }
    function toggleDrawer() {
        document.getElementById('sideDrawer').classList.toggle('active');
        document.getElementById('drawerOverlay').classList.toggle('active');
    }
    
    // Force render on load
    setTimeout(() => { currentCurrency = 'USD'; toggleCurrency(); }, 100);