function initiatePayment(planName, usd, inr) {
        selectedPlan = { name: planName, usd, inr };
        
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
        
        if (currentCurrency === 'INR') { switchPayment('razorpay'); } else { switchPayment('paypal'); }
        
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
     