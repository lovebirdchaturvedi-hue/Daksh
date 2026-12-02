import re
import codecs

with codecs.open('membership.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update initiatePayment function to handle INR Only and 30,000 plan
old_initiate = '''function initiatePayment(planName, usd, inr) {
        selectedPlan = { name: planName, usd, inr };'''

new_initiate = '''function initiatePayment(planName, usd, inr) {
        selectedPlan = { name: planName, usd, inr };
        
        // Hide PayPal for INR-only plans like New Exporter Plan
        const tabPayPal = document.getElementById('tab-paypal');
        if (inr === 30000 || planName.includes('New Exporter')) {
            if (tabPayPal) tabPayPal.style.display = 'none';
            currentCurrency = 'INR';
        } else {
            if (tabPayPal) tabPayPal.style.display = 'inline-block';
        }'''

if old_initiate in content:
    content = content.replace(old_initiate, new_initiate)
    print("Updated initiatePayment in membership.html")
else:
    print("WARNING: old_initiate not found exactly")

# 2. Update initiateRazorpay redirect logic to send to 9266418868 for this plan
old_rzp_redirect = '''if (verifyData.success) {
                            if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }
                        }'''

new_rzp_redirect = '''if (verifyData.success) {
                            if (selectedPlan.name.includes('New Exporter') || selectedPlan.inr === 30000) {
                                let redirectUrl = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have successfully paid ₹30,000 for the New Exporter Complete Training & Document Assistance Plan. Please start my onboarding.');
                                window.location.href = redirectUrl;
                            } else if (selectedPlan.name.includes('Trial')) {
                                let redirectUrl = 'https://wa.me/919990332340?text=Hi,%20I%20have%20successfully%20paid%20for%20the%20' + encodeURIComponent(selectedPlan.name) + '%20plan.%20Please%20send%20me%20the%20details.';
                                window.location.href = redirectUrl;
                            } else {
                                window.location.href = '/payment-status.html';
                            }
                        }'''

if old_rzp_redirect in content:
    content = content.replace(old_rzp_redirect, new_rzp_redirect)
    print("Updated initiateRazorpay redirect in membership.html")
else:
    print("WARNING: old_rzp_redirect not found exactly")

# 3. Update manual UPI button in manualSection to check for 30000 plan
old_manual_btn = '''<button class="btn" style="margin-top: auto; background: #22c55e; color: white;" onclick="window.location.href='https://wa.me/919990332340?text=I%20have%20made%20the%20Manual%20UPI%20payment.%20Here%20is%20the%20screenshot.'">Verify & Activate Access</button>'''

new_manual_btn = '''<button class="btn" style="margin-top: auto; background: #22c55e; color: white;" onclick="verifyManualPayment()">Verify & Activate Access</button>
<script>
function verifyManualPayment() {
    if (selectedPlan && (selectedPlan.inr === 30000 || selectedPlan.name.includes('New Exporter'))) {
        window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have made the UPI payment of ₹30,000 for the New Exporter Training Plan. Here is my transaction screenshot.');
    } else {
        window.location.href = 'https://wa.me/919990332340?text=I%20have%20made%20the%20Manual%20UPI%20payment.%20Here%20is%20the%20screenshot.';
    }
}
</script>'''

if old_manual_btn in content:
    content = content.replace(old_manual_btn, new_manual_btn)
    print("Updated manual UPI verify button in membership.html")
else:
    print("WARNING: old_manual_btn not found exactly")

# 4. Update URLSearchParams to support ?plan=new-exporter
old_urlparams = '''if (urlParams.get('buy') === '3') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers', 59, 4999);
            }, 500);
        }'''

new_urlparams = '''if (urlParams.get('buy') === '3') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers', 59, 4999);
            }, 500);
        } else if (urlParams.get('plan') === 'new-exporter' || urlParams.get('buy') === 'new-exporter') {
            setTimeout(() => {
                initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000);
            }, 500);
        }'''

if old_urlparams in content:
    content = content.replace(old_urlparams, new_urlparams)
    print("Updated URLSearchParams in membership.html")
else:
    print("WARNING: old_urlparams not found exactly")

# 5. Insert the Bilingual New Exporter Card right above the pricing-tabs in membership.html
new_exporter_card_html = '''
    <!-- ============================================== -->
    <!-- NEW EXPORTER LAUNCHPAD PLAN (HINDI + ENGLISH) -->
    <!-- ============================================== -->
    <div class="new-exporter-card" style="background: linear-gradient(135deg, rgba(15, 23, 42, 0.98), rgba(2, 6, 23, 0.99)); border: 2px solid var(--gold, #d4af37); border-radius: 24px; padding: 40px 35px; max-width: 950px; margin: 0 auto 50px auto; position: relative; box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6), 0 0 30px rgba(212, 175, 55, 0.2); text-align: left; overflow: hidden;">
        
        <!-- TOP BADGES -->
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 20px;">
            <span style="background: linear-gradient(90deg, #f59e0b, #d97706); color: #000; font-weight: 900; font-size: 12px; padding: 6px 16px; border-radius: 50px; text-transform: uppercase; letter-spacing: 1px;">
                🚀 NEW EXPORTER FOUNDATION | नए निर्यातकों के लिए विशेष योजना
            </span>
            <span style="color: #4ade80; font-size: 13px; font-weight: 700; background: rgba(74, 222, 128, 0.1); border: 1px solid rgba(74, 222, 128, 0.3); padding: 4px 12px; border-radius: 20px;">
                ● 100% HANDHOLDING & PRACTICAL GUIDANCE
            </span>
        </div>

        <!-- MAIN HEADINGS (BILINGUAL) -->
        <h3 style="font-family: 'Playfair Display', serif; font-size: 32px; color: #fff; margin-bottom: 8px; line-height: 1.3;">
            First-Time Exporter Launchpad
            <span style="display: block; font-size: 23px; color: var(--gold, #d4af37); font-family: sans-serif; font-weight: 700; margin-top: 6px;">
                शुरुआती निर्यातक संपूर्ण ट्रेनिंग व दस्तावेज़ सहायता कार्यक्रम
            </span>
        </h3>

        <!-- PROBLEM SOLVER / REASSURANCE STATEMENT -->
        <div style="background: rgba(212, 175, 55, 0.08); border-left: 4px solid var(--gold, #d4af37); padding: 18px 20px; border-radius: 0 12px 12px 0; margin: 25px 0 30px 0;">
            <p style="color: #f8fafc; font-size: 16px; font-weight: 600; margin: 0 0 8px 0; line-height: 1.5;">
                "Totally new to exporting? Don't know where to start? Have zero legal documents? Don't worry — we guide you hand-in-hand through every single step until your first shipment."
            </p>
            <p style="color: #cbd5e1; font-size: 15px; margin: 0; line-height: 1.6;">
                "क्या आप एक्सपोर्ट व्यापार में बिल्कुल नए हैं? कोई अनुभव नहीं है और पास में कोई लीगल डॉक्यूमेंट्स भी नहीं हैं? बिल्कुल चिंता मत कीजिए — शून्य से लेकर पहले सफल एक्सपोर्ट तक, हम आपको पूरी व्यावहारिक ट्रेनिंग और कानूनी दस्तावेज़ों में पूरा सहयोग देंगे।"
            </p>
        </div>

        <!-- PRICE BLOCK (INR ONLY) -->
        <div style="display: flex; align-items: baseline; gap: 15px; margin-bottom: 25px; flex-wrap: wrap;">
            <span style="font-size: 46px; font-weight: 900; color: #fff; text-shadow: 0 2px 10px rgba(255,255,255,0.2);">
                ₹30,000
            </span>
            <span style="color: #94a3b8; font-size: 15px; font-weight: 600;">
                (One-Time Complete Package / एकमुश्त शुल्क — <b style="color: #facc15;">INR Only</b>)
            </span>
        </div>

        <!-- FEATURES GRID (BILINGUAL) -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-bottom: 30px;">
            
            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); padding: 18px; border-radius: 12px;">
                <div style="color: #facc15; font-size: 15px; font-weight: 700; margin-bottom: 6px;">
                    🎓 Complete Practical Training | संपूर्ण प्रैक्टिकल ट्रेनिंग
                </div>
                <div style="color: #94a3b8; font-size: 13px; line-height: 1.6;">
                    International market selection, finding genuine buyers, pricing calculation (FOB/CIF), and sales contract drafting.<br>
                    <i style="color: #cbd5e1;">(प्रॉडक्ट चयन, विदेशी खरीदार ढूंढना, रेट निकालना और सेफ कॉन्ट्रैक्ट बनाना सीखें।)</i>
                </div>
            </div>

            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); padding: 18px; border-radius: 12px;">
                <div style="color: #facc15; font-size: 15px; font-weight: 700; margin-bottom: 6px;">
                    📑 Legal Documents Assistance | कानूनी दस्तावेज़ सुविधा
                </div>
                <div style="color: #94a3b8; font-size: 13px; line-height: 1.6;">
                    End-to-end guidance & assistance for IEC, GST, RCMC/APEDA, AD Code Bank Registration, Port Code & Icegate.<br>
                    <i style="color: #cbd5e1;">(IEC, GST, APEDA/RCMC, AD Code व पोर्ट रजिस्ट्रेशन में हमारी टीम का पूरा मार्गदर्शन व सहयोग।)</i>
                </div>
            </div>

            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); padding: 18px; border-radius: 12px;">
                <div style="color: #facc15; font-size: 15px; font-weight: 700; margin-bottom: 6px;">
                    🛡️ Payment Safety & Fraud Protection | सुरक्षित भुगतान
                </div>
                <div style="color: #94a3b8; font-size: 13px; line-height: 1.6;">
                    Master safe international payment terms: 100% Advance TT, Letters of Credit (LC), and avoiding international buyer scams.<br>
                    <i style="color: #cbd5e1;">(विदेशी धोखाधड़ी से बचाव, सेफ लेटर ऑफ क्रेडिट और एडवांस पेमेंट के अचूक नियम।)</i>
                </div>
            </div>

            <div style="background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); padding: 18px; border-radius: 12px;">
                <div style="color: #facc15; font-size: 15px; font-weight: 700; margin-bottom: 6px;">
                    🤝 Dedicated 1-on-1 Mentor | पर्सनल मेंटर व सहायता
                </div>
                <div style="color: #94a3b8; font-size: 13px; line-height: 1.6;">
                    Direct phone & WhatsApp support with experienced trade managers until you prepare your first container shipment.<br>
                    <i style="color: #cbd5e1;">(पहले कंसाइनमेंट तक सीधा व्हाट्सएप व फोन कॉल सपोर्ट हर सवाल के जवाब के लिए।)</i>
                </div>
            </div>

        </div>

        <!-- DOCUMENT FEES DISCLAIMER -->
        <div style="background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.2); border-radius: 10px; padding: 12px 18px; margin-bottom: 30px; font-size: 13px; color: #fca5a5; line-height: 1.5;">
            <b>⚖️ Please Note / ध्यान दें:</b> Our ₹30,000 package includes complete practical training, trade strategy, buyer consultation, and end-to-end documentation assistance. Official government/statutory application fees for registrations (such as IEC/GST/APEDA) are payable directly at actuals by the applicant.<br>
            <i>(हमारी ₹30,000 की फीस में पूरी ट्रेनिंग, स्ट्रैटेजी और डॉक्यूमेंटेशन सहयोग शामिल है। सरकारी/वैधानिक रजिस्ट्रेशन फीस आवेदक द्वारा सीधे सरकारी पोर्टल पर वहन की जाएगी।)</i>
        </div>

        <!-- ACTION BUTTONS -->
        <div style="display: flex; gap: 20px; align-items: center; flex-wrap: wrap;">
            <button class="btn" style="background: linear-gradient(135deg, #22c55e, #16a34a); color: #fff; font-weight: 900; font-size: 18px; padding: 18px 38px; border-radius: 50px; border: 2px solid #4ade80; cursor: pointer; box-shadow: 0 10px 25px rgba(34, 197, 94, 0.4); text-transform: uppercase; letter-spacing: 1px; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.03)'" onmouseout="this.style.transform='scale(1)'" onclick="initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000)">
                💳 PAY NOW — ₹30,000 (अभी पे करें)
            </button>

            <a href="https://wa.me/919266418868?text=Hi%2C%20I%20am%20a%20new%20exporter%20and%20want%20to%20know%20more%20about%20the%20Rs.30%2C000%20Training%20%26%20Document%20Assistance%20Plan." target="_blank" class="btn" style="background: rgba(30, 41, 59, 0.9); color: #fff; font-weight: 700; font-size: 16px; padding: 16px 30px; border-radius: 50px; border: 1px solid rgba(255,255,255,0.2); text-decoration: none; display: inline-flex; align-items: center; gap: 10px; transition: background 0.3s;" onmouseover="this.style.background='rgba(255,255,255,0.1)'" onmouseout="this.style.background='rgba(30, 41, 59, 0.9)'">
                💬 Chat on WhatsApp (9266418868)
            </a>
        </div>

        <div style="margin-top: 15px; font-size: 13px; color: #94a3b8;">
            🔒 100% Secure Transaction via Razorpay / UPI. Immediate direct redirection to senior mentor WhatsApp (<b>9266418868</b>) upon payment.
        </div>

    </div>
'''

target_tag = '<div class="pricing-tabs">'
if target_tag in content:
    content = content.replace(target_tag, new_exporter_card_html + '\n    ' + target_tag)
    print("Inserted new_exporter_card_html right above pricing-tabs in membership.html")
else:
    print("WARNING: target_tag <div class=\"pricing-tabs\"> not found in membership.html")

with codecs.open('membership.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved changes to membership.html")
