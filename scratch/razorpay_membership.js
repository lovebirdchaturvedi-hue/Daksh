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
                            if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }
                        } else {
               