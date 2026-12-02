import codecs

with codecs.open('membership.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update initiatePayment to hide PayPal and force INR for 30,000 plan
target1 = '''function initiatePayment(planName, usd, inr) {
        selectedPlan = { name: planName, usd, inr };'''

replacement1 = '''function initiatePayment(planName, usd, inr) {
        selectedPlan = { name: planName, usd, inr };
        
        // Hide PayPal for INR-only plans like New Exporter Plan
        const tabPayPal = document.getElementById('tab-paypal');
        if (inr === 30000 || planName.includes('New Exporter')) {
            if (tabPayPal) tabPayPal.style.display = 'none';
            currentCurrency = 'INR';
        } else {
            if (tabPayPal) tabPayPal.style.display = 'inline-block';
        }'''

assert target1 in content, "target1 not found in membership.html"
content = content.replace(target1, replacement1, 1)
print("1. initiatePayment updated successfully")

# 2. Update verifyData.success redirect
target2 = '''const verifyData = await verifyRes.json();
                        if (verifyData.success) {
                            if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }'''

replacement2 = '''const verifyData = await verifyRes.json();
                        if (verifyData.success) {
                            if (selectedPlan.name.includes('New Exporter') || selectedPlan.inr === 30000) {
                                let redirectUrl = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have successfully paid ₹30,000 for the New Exporter Complete Training & Document Assistance Plan. Please start my onboarding.');
                                window.location.href = redirectUrl;
                            } else if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }'''

assert target2 in content, "target2 not found in membership.html"
content = content.replace(target2, replacement2, 1)
print("2. Razorpay verify redirect updated successfully")

# 3. Update urlParams
target3 = '''        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('buy') === '3') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers', 59, 4999);
            }, 500);
        }'''

replacement3 = '''        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('buy') === '3') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers', 59, 4999);
            }, 500);
        } else if (urlParams.get('plan') === 'new-exporter' || urlParams.get('buy') === 'new-exporter') {
            setTimeout(() => {
                initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000);
            }, 500);
        }'''

assert target3 in content, "target3 not found in membership.html"
content = content.replace(target3, replacement3, 1)
print("3. urlParams updated successfully")

with codecs.open('membership.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved all updates to membership.html!")
