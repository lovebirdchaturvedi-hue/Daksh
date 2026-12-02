import codecs
import re

with codecs.open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Normalize newlines for reliable matching
normalized = content.replace('\r\n', '\n')

card_html = '''
        <!-- ============================================== -->
        <!-- NEW EXPORTER LAUNCHPAD PLAN (HINDI + ENGLISH) -->
        <!-- ============================================== -->
        <div class="new-exporter-card" style="background: linear-gradient(135deg, rgba(15, 23, 42, 0.98), rgba(2, 6, 23, 0.99)); border: 2px solid var(--gold, #d4af37); border-radius: 24px; padding: 45px 35px; max-width: 950px; margin: 0 auto 55px auto; position: relative; box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6), 0 0 30px rgba(212, 175, 55, 0.2); text-align: left; overflow: hidden;">
            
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

            <!-- PAYMENT METHOD OPTIONS / EITHER WAY -->
            <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(212, 175, 55, 0.4); border-radius: 16px; padding: 25px; margin-bottom: 25px;">
                <div style="color: #facc15; font-weight: 800; font-size: 15px; margin-bottom: 15px; text-transform: uppercase; letter-spacing: 1px;">
                    💳 Choose How You Want To Pay (दोनों तरह से भुगतान स्वीकार्य):
                </div>
                
                <div style="display: flex; gap: 15px; flex-wrap: wrap; align-items: center;">
                    <!-- OPTION 1: RAZORPAY -->
                    <button id="payNewExpHomeBtn" class="btn" style="flex: 1; min-width: 260px; background: linear-gradient(135deg, #22c55e, #16a34a); color: #fff; font-weight: 900; font-size: 16px; padding: 16px 25px; border-radius: 50px; border: 2px solid #4ade80; cursor: pointer; box-shadow: 0 8px 20px rgba(34, 197, 94, 0.35); text-transform: uppercase; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'" onclick="payNewExporterHome()">
                        💳 Pay via Razorpay — ₹30,000<br>
                        <span style="font-size: 12px; font-weight: 500; text-transform: none; opacity: 0.9;">(Debit/Credit Card, UPI, NetBanking)</span>
                    </button>

                    <!-- OPTION 2: BHIM / UPI QR -->
                    <a href="/membership.html?plan=new-exporter&method=manual" class="btn" style="flex: 1; min-width: 260px; background: linear-gradient(135deg, #0284c7, #0369a1); color: #fff; font-weight: 900; font-size: 16px; padding: 16px 25px; border-radius: 50px; border: 2px solid #38bdf8; text-decoration: none; text-align: center; box-shadow: 0 8px 20px rgba(2, 132, 199, 0.35); text-transform: uppercase; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'">
                        📱 Pay via BHIM / UPI QR — ₹30,000<br>
                        <span style="font-size: 12px; font-weight: 500; text-transform: none; opacity: 0.9;">(BHIM, GPay, PhonePe, Paytm QR)</span>
                    </a>
                </div>

                <!-- WHATSAPP ADVISOR BUTTON -->
                <div style="margin-top: 15px; text-align: center;">
                    <a href="https://wa.me/919266418868?text=Hi%2C%20I%20am%20a%20new%20exporter%20and%20want%20to%20know%20more%20about%20the%20Rs.30%2C000%20Training%20%26%20Document%20Assistance%20Plan." target="_blank" style="color: #cbd5e1; font-size: 14px; text-decoration: underline; font-weight: 600; display: inline-flex; align-items: center; gap: 8px;">
                        <span>💬 Have questions first? Talk directly on WhatsApp (9266418868)</span>
                    </a>
                </div>
            </div>

            <div style="font-size: 13px; color: #94a3b8;">
                🔒 100% Encrypted & Secure. Upon completing payment, you are automatically redirected to our senior onboarding desk on WhatsApp: <b style="color: #4ade80;">+91 9266418868</b>.
            </div>

        </div>
'''

scripts_to_add = '''
  <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
  <script>
  async function payNewExporterHome() {
      const btn = document.getElementById('payNewExpHomeBtn');
      const origText = btn ? btn.innerHTML : '';
      if (btn) { btn.innerText = 'Connecting...'; btn.disabled = true; }
      try {
          const res = await fetch('/api/razorpay-create-order', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ amount: 30000, currency: 'INR', receipt: 'new_exp_' + Date.now() })
          });
          const data = await res.json();
          if (!res.ok || !data.id) {
              window.location.href = '/membership.html?plan=new-exporter&method=razorpay';
              return;
          }
          var options = {
              "key": data.key_id || "rzp_test_TMQmeVth3hlUux",
              "amount": data.amount,
              "currency": "INR",
              "name": "APD Global Trade",
              "description": "New Exporter Launchpad (Training + Doc Support)",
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
                          window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have successfully paid ₹30,000 for the New Exporter Complete Training & Document Assistance Plan. Please start my onboarding.');
                      } else {
                          window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have paid ₹30,000 (Payment ID: ' + response.razorpay_payment_id + '). Please verify and start my onboarding.');
                      }
                  } catch(e) {
                      window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have paid ₹30,000 (Payment ID: ' + response.razorpay_payment_id + '). Please verify and start my onboarding.');
                  }
              },
              "modal": {
                  "ondismiss": function() {
                      if (btn) { btn.innerHTML = origText; btn.disabled = false; }
                  }
              },
              "theme": { "color": "#d4af37" }
          };
          var rzp = new Razorpay(options);
          rzp.open();
      } catch(err) {
          window.location.href = '/membership.html?plan=new-exporter&method=razorpay';
      }
  }
  </script>
'''

# 1. Add scripts before </body> in index.html
if 'payNewExporterHome' not in normalized:
    assert '</body>' in normalized, "</body> not found in index.html"
    normalized = normalized.replace('</body>', scripts_to_add.strip() + '\n</body>', 1)
    print("Added checkout scripts to index.html")

# 2. Insert card right before CONFUSED section in index.html
target_confused = '<h3 style="color: #fff; font-size: 32px; font-weight: 800; margin-bottom: 30px;">🤔 <span style="color: #ef4444; text-shadow: 0 0 10px rgba(239, 68, 68, 0.8);">CONFUSED?</span> Start Small.</h3>'

if 'First-Time Exporter Launchpad' not in normalized:
    assert target_confused in normalized, "target_confused not found in index.html"
    normalized = normalized.replace(target_confused, card_html.strip() + '\n\n        ' + target_confused, 1)
    print("Inserted card into index.html")
else:
    print("Card already in index.html, replacing...")
    old_card_pattern = r'<div class="new-exporter-card".*?</div>\s*</div>\s*(?=\s*<h3 style="color: #fff; font-size: 32px; font-weight: 800; margin-bottom: 30px;">🤔)'
    normalized = re.sub(old_card_pattern, card_html.strip() + '\n\n        ', normalized, flags=re.DOTALL)
    print("Updated card in index.html")

with codecs.open('index.html', 'w', encoding='utf-8') as f:
    f.write(normalized)

print("Saved changes to index.html successfully!")
